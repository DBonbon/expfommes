# src/documentation/page_catalog/tests/test_page_catalog.py
"""
Unit tests for the Page Catalog monitor. No database access.

Model-specific assertions use only facts present in the real Fommes code
(ArticlePage.body / .topics / .cover_image, InitiativePage under
SpecificationPage, DecisionPolicyRelationship), so the same file runs against
the real `main` app.
"""
import io
import json

import pytest
import yaml
from django.core.management import call_command
from django.core.management.base import CommandError

from documentation.page_catalog.catalog import CatalogWriteError, parse_catalog, set_reviewed_fingerprint
from documentation.page_catalog.decisions import find_context, parse_decisions
from documentation.page_catalog.inventory import (
    CHANGED_NO_REVIEW, CHANGED_REVIEW, NEW, REMOVED, UNCHANGED,
    build_inventory, build_snapshot, compare_snapshots, dump_snapshot, fingerprint,
)
from documentation.page_catalog.reconcile import reconcile


# ----------------------------------------------------------------- helpers
def record(label="main.XPage", parents=("main.HomePage",), children=(), streamfields=None,
           page_relations=(), supporting=(), creatable=True, display="x page"):
    streamfields = streamfields if streamfields is not None else {"body": ["paragraph"]}
    structure = {
        "is_creatable": creatable, "max_count": None, "max_count_per_parent": None,
        "parent_page_types": sorted(parents), "subpage_types": sorted(children),
        "streamfields": sorted(streamfields), "page_relations": sorted(page_relations),
    }
    return {
        "model": label, "class_name": label.split(".")[1], "display_name": display,
        "module": "main.pages.x", "structure": structure,
        "capabilities": {"streamfield_blocks": streamfields, "supporting_relations": sorted(supporting)},
        "fingerprint": fingerprint(structure),
    }


def entry_yaml(label, relevant=True, fp=None):
    if not relevant:
        return f"  - model: {label}\n    admin_relevance: false\n"
    text = (f"  - model: {label}\n    name: {label.split('.')[1]}\n    category: editorial\n"
            f"    purpose: >\n      Human text for {label}.\n    choose_when:\n      - a reason\n")
    return text + (f'    reviewed_fingerprint: "{fp}"\n' if fp else "")


def catalog_yaml(labels, **kw):
    return "# Page Catalog\nschema_version: 1\npages:\n" + "".join(entry_yaml(l, **kw) for l in labels)


# ------------------------------------------------------------- extraction
@pytest.fixture(scope="module")
def inventory():
    return build_inventory("main")


def test_inventory_only_concrete_main_pages_and_deterministic(inventory):
    assert inventory and all(label.startswith("main.") for label in inventory)
    assert json.dumps(inventory, sort_keys=True) == json.dumps(build_inventory("main"), sort_keys=True)
    for rec in inventory.values():
        assert len(rec["fingerprint"]) == 12
        assert all("." in p for p in rec["structure"]["parent_page_types"])


def test_effective_parents_resolved(inventory):
    assert inventory["main.InitiativePage"]["structure"]["parent_page_types"] == ["main.SpecificationPage"]
    assert "main.InitiativePage" in inventory["main.SpecificationPage"]["structure"]["subpage_types"]


def test_streamfield_and_relation_kinds(inventory):
    article = inventory["main.ArticlePage"]
    assert "body" in article["structure"]["streamfields"]
    assert article["capabilities"]["streamfield_blocks"]["body"]
    assert "topics->main.TopicPage" in article["structure"]["page_relations"]
    assert "cover_image->wagtailimages.Image" in article["capabilities"]["supporting_relations"]
    assert not any(r.startswith("_revisions") for r in article["capabilities"]["supporting_relations"])


def test_via_relationship_model(inventory):
    rels = inventory["main.DecisionPage"]["structure"]["page_relations"]
    assert any(r.endswith(":policy->main.PolicyPage") and "DecisionPolicyRelationship" in r for r in rels)


# ------------------------------------------------------ change classification
def test_fingerprint_ignores_capabilities_and_names():
    a = record()
    b = record(streamfields={"body": ["paragraph", "gallery"]}, supporting=["img->wagtailimages.Image"],
               display="renamed")
    assert a["fingerprint"] == b["fingerprint"]


@pytest.mark.parametrize("change, expected", [
    ({"streamfields": {"body": ["paragraph", "gallery"]}}, CHANGED_NO_REVIEW),
    ({"supporting": ["img->wagtailimages.Image"]}, CHANGED_NO_REVIEW),
    ({"display": "other name"}, CHANGED_NO_REVIEW),
    ({"parents": ("main.HomePage", "main.DomainPage")}, CHANGED_REVIEW),
    ({"children": ("main.TopicPage",)}, CHANGED_REVIEW),
    ({"creatable": False}, CHANGED_REVIEW),
    ({"streamfields": {"body": ["paragraph"], "sidebar": ["x"]}}, CHANGED_REVIEW),
    ({"page_relations": ["topics->main.TopicPage"]}, CHANGED_REVIEW),
    ({}, UNCHANGED),
])
def test_snapshot_classification(change, expected):
    result = compare_snapshots({"main.XPage": record()}, {"main.XPage": record(**change)})
    assert result["main.XPage"]["status"] == expected


def test_snapshot_new_and_removed():
    result = compare_snapshots({"main.OldPage": record("main.OldPage")}, {"main.NewPage": record("main.NewPage")})
    assert result["main.OldPage"]["status"] == REMOVED and result["main.NewPage"]["status"] == NEW


def test_snapshot_file_is_deterministic():
    pages = {"main.XPage": record()}
    assert dump_snapshot(build_snapshot(pages, "main")) == dump_snapshot(build_snapshot(pages, "main"))


# ----------------------------------------------------------------- catalog
def test_catalog_validation():
    text = catalog_yaml(["main.APage"]) + entry_yaml("main.SysPage", relevant=False) + \
        "  - model: main.EmptyPage\n    name: Empty\n  - model: main.APage\n    choose-when: [x]\n"
    cat = parse_catalog(text)
    assert "main.SysPage" not in cat.problems            # exclusion needs no prose
    assert "incomplete" in cat.problems["main.EmptyPage"][0]
    assert "duplicate" in cat.problems["main.APage"][0]
    assert not cat.relevant("main.SysPage")


def test_fingerprint_write_preserves_everything_else():
    text = catalog_yaml(["main.APage", "main.BPage"]).replace("a reason", "a reason  # keep me")
    out = set_reviewed_fingerprint(text, "main.BPage", "000000000123")   # digits: must stay a string
    assert yaml.safe_load(out)["pages"][1]["reviewed_fingerprint"] == "000000000123"
    assert out.replace('    reviewed_fingerprint: "000000000123"\n', "", 1) == text
    again = set_reviewed_fingerprint(out, "main.BPage", "abcabcabcabc")  # replaces, not duplicates
    assert again.count("reviewed_fingerprint") == 1


def test_fingerprint_write_keeps_crlf():
    text = catalog_yaml(["main.APage"]).replace("\n", "\r\n")
    out = set_reviewed_fingerprint(text, "main.APage", "abcabcabcabc")
    assert "\n" not in out.replace("\r\n", "")


def test_fingerprint_write_refuses_unknown_entry():
    with pytest.raises(CatalogWriteError):
        set_reviewed_fingerprint(catalog_yaml(["main.APage"]), "main.ZPage", "abcabcabcabc")


# --------------------------------------------------------------- decisions
DECISIONS = """## Index
| D-099 | x | ArticlePage mentioned only in the index | x |
### D-048 — RulePage → PolicyPage Rename; Field Cleanup
RulePage becomes PolicyPage.
### D-056 — SpecificationPage / InitiativePage
Body mentions InitiativePage twice: InitiativePage.
"""


def test_decisions_parsed_from_headings_not_index():
    records = parse_decisions(DECISIONS)
    assert [r[0] for r in records] == ["D-048", "D-056"]
    assert find_context(records, ["ArticlePage"]) == []
    assert find_context(records, ["InitiativePage"])[0][0] == "D-056"


# ----------------------------------------------------------------- reconcile
def test_reconcile_coverage_blocks_on_missing_and_orphaned():
    pages = {"main.APage": record("main.APage"), "main.NewPage": record("main.NewPage")}
    cat = parse_catalog(catalog_yaml(["main.APage", "main.GonePage"]))
    result = reconcile(pages, cat, "main")
    assert result.missing == ["main.NewPage"] and result.orphaned == ["main.GonePage"]
    assert result.blocking


def test_reconcile_exclusion_is_not_a_gap():
    pages = {"main.SysPage": record("main.SysPage")}
    result = reconcile(pages, parse_catalog(catalog_yaml(["main.SysPage"], relevant=False)), "main")
    assert not result.blocking and result.excluded == ["main.SysPage"] and not result.open_reviews


def test_review_persists_until_marked_even_after_snapshot_regeneration():
    old, new = record("main.APage"), record("main.APage", children=("main.TopicPage",))
    cat = parse_catalog(catalog_yaml(["main.APage"], fp=old["fingerprint"]))
    snap1 = build_snapshot({"main.APage": old}, "main")
    # snapshot regenerated after the change: review must still be open, with the exact diff
    snap2 = build_snapshot({"main.APage": new}, "main", snap1, {"main.APage": old["fingerprint"]})
    result = reconcile({"main.APage": new}, cat, "main", snap2)
    assert not result.blocking
    [review] = result.open_reviews
    assert review["changes"] == ["subpage_types: + main.TopicPage"]
    marked = parse_catalog(catalog_yaml(["main.APage"], fp=new["fingerprint"]))
    assert reconcile({"main.APage": new}, marked, "main", snap2).open_reviews == []


def test_unbaselined_entry_is_open_review_not_failure():
    pages = {"main.APage": record("main.APage")}
    result = reconcile(pages, parse_catalog(catalog_yaml(["main.APage"])), "main")
    assert not result.blocking and result.open_reviews[0]["reason"] == "not baselined"


def test_rename_candidate_reported_not_applied():
    old = record("main.RulePage", parents=("main.DomainPage",))
    pages = {"main.PolicyPage": record("main.PolicyPage", parents=("main.DomainPage",))}
    cat = parse_catalog(catalog_yaml(["main.RulePage"]))
    result = reconcile(pages, cat, "main", build_snapshot({"main.RulePage": old}, "main"),
                       parse_decisions(DECISIONS), "decisions.md")
    [cand] = result.rename_candidates
    assert (cand["old"], cand["new"]) == ("main.RulePage", "main.PolicyPage")
    assert any("D-048" in e for e in cand["evidence"])
    assert result.blocking                      # still a human decision


# ------------------------------------------------------------------ command
@pytest.fixture
def catalog_dir(tmp_path):
    return tmp_path


def run(catalog_dir, *args):
    call_command("check_page_catalog", "--catalog-dir", str(catalog_dir), *args, stdout=io.StringIO())


def test_command_check_fails_without_catalog_and_writes_nothing(catalog_dir):
    with pytest.raises(CommandError) as exc:
        run(catalog_dir, "--check")
    assert exc.value.returncode == 1
    assert list(catalog_dir.iterdir()) == []


def test_command_full_cycle(catalog_dir, inventory):
    path = catalog_dir / "catalog.yaml"
    path.write_text(catalog_yaml(sorted(inventory)), encoding="utf-8")
    human_before = [{k: v for k, v in e.items() if k != "reviewed_fingerprint"}
                    for e in yaml.safe_load(path.read_text())["pages"]]

    run(catalog_dir)                                           # regenerate state + report
    state = (catalog_dir / "backend-state.json").read_bytes()
    assert "Not yet baselined" in (catalog_dir / "review-report.md").read_text()
    run(catalog_dir)
    assert (catalog_dir / "backend-state.json").read_bytes() == state      # deterministic

    run(catalog_dir, "--baseline")
    assert "Open catalog reviews" in (catalog_dir / "review-report.md").read_text()
    assert "None." in (catalog_dir / "review-report.md").read_text()
    after = yaml.safe_load(path.read_text())["pages"]
    assert [{k: v for k, v in e.items() if k != "reviewed_fingerprint"} for e in after] == human_before
    run(catalog_dir, "--check")                                # passes, exit 0

    label = sorted(inventory)[0]                               # simulate a stale review
    text = path.read_text().replace(f'"{inventory[label]["fingerprint"]}"', '"ffffffffffff"', 1)
    path.write_text(text)
    run(catalog_dir); run(catalog_dir)                         # regeneration must not clear it
    assert f"**{label}** — {CHANGED_REVIEW}" in (catalog_dir / "review-report.md").read_text()
    run(catalog_dir, "--mark-reviewed", label)
    assert "None." in (catalog_dir / "review-report.md").read_text()


def test_command_orphan_and_bad_args(catalog_dir, inventory):
    (catalog_dir / "catalog.yaml").write_text(catalog_yaml(sorted(inventory) + ["main.GonePage"]))
    with pytest.raises(CommandError) as exc:
        run(catalog_dir, "--check")
    assert exc.value.returncode == 1
    with pytest.raises(CommandError) as exc:
        run(catalog_dir, "--mark-reviewed", "main.GonePage")
    assert exc.value.returncode == 2
    with pytest.raises(CommandError) as exc:
        call_command("check_page_catalog", "--catalog-dir", str(catalog_dir / "nope"))
    assert exc.value.returncode == 2