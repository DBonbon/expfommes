# src/documentation/page_guides/tests/test_page_guides.py
"""
Page Guide extraction tests. No database access.

Model-specific assertions use only facts declared in the real Fommes code:
src/main/pages/section/section_landing.py, src/main/blocks/page_blocks.py
(HomePageStoryBlock) and src/main/mixins.py (EnhancedPanelMixin tab names),
so the same file runs against the real `main` app.
"""
import io
import json

import pytest
from django.core.management import call_command
from django.core.management.base import CommandError
from wagtail.admin.panels import InlinePanel, Panel

from documentation.page_catalog.inventory import build_inventory, build_snapshot
from documentation.page_catalog.catalog import parse_catalog
from documentation.page_catalog.inventory import discover_page_models
from documentation.page_guides.extract import (
    ExtractionError, _help, _panel_type, _project_module_prefixes, _project_override, extract_page_guide,
)
from documentation.page_guides.state import build_state, dump_state, resolve_population
from main.models import SectionLandingPage

CATALOG_OWNED_KEYS = {"parent_page_types", "subpage_types", "is_creatable", "max_count",
                      "max_count_per_parent", "page_relations", "supporting_relations"}
REAL_BLOCK_ORDER = ["hero", "headline", "highlight", "teaser", "icon_bullets", "tools_showcase",
                    "FAQ", "standalone_cta", "logos", "video", "embed"]


@pytest.fixture(scope="module")
def catalog_state():
    # Test-only: the page guide code itself reads the committed catalog state, not the extractor.
    return build_snapshot(build_inventory("main"), "main")


@pytest.fixture(scope="module")
def guide(catalog_state):
    return extract_page_guide(SectionLandingPage, catalog_state)


def _field(guide, name):
    return next(f for f in guide["fields"] if f["name"] == name)


def _panel_fields(nodes):
    for node in nodes:
        if "field" in node:
            yield node["field"]
        yield from _panel_fields(node.get("children", []))


def _walk(nodes):
    for node in nodes:
        yield node
        yield from _walk(node.get("children", []))


def _inline_panels(panel, form_class, prefix=""):
    """Independent walk of the real edit handler: (path, InlinePanel, formset class)."""
    for child in getattr(panel, "children", None) or []:
        if isinstance(child, InlinePanel):
            formset = form_class.formsets[child.relation_name]
            path = prefix + child.relation_name
            yield path, child, formset
            yield from _inline_panels(child.child_edit_handler, formset.form, path + ".")
        else:
            yield from _inline_panels(child, form_class, prefix)


def _state_inlines(inlines, prefix=""):
    for inline in inlines:
        yield prefix + inline["relation"], inline
        yield from _state_inlines(inline.get("inlines", []), prefix + inline["relation"] + ".")


def _all_keys(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield k
            yield from _all_keys(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _all_keys(v)


# ----------------------------------------------------------- 1. interface = real edit handler
def test_tabs_come_from_enhanced_panel_mixin(guide):
    headings = [t.get("heading") for t in guide["interface"]]
    assert headings[0] == "Content" and "SEO" in headings
    assert all(t["type"] == "tab" for t in guide["interface"])


def test_every_admin_form_field_is_accounted_for(guide):
    form_fields = set(SectionLandingPage.get_edit_handler().get_form_class().base_fields)
    placed = list(_panel_fields(guide["interface"]))
    assert len(placed) == len(set(placed))                              # each control once
    assert set(placed) | set(guide["form_fields_outside_panels"]) == form_fields
    assert [f["name"] for f in guide["fields"]] == placed               # field list keeps panel order


@pytest.mark.parametrize("model", discover_page_models("main"), ids=lambda m: m._meta.label)
def test_every_page_model_accounts_for_its_admin_form(model, catalog_state):
    """Extractor correctness on every main page model (superset of the catalog population)."""
    entry = extract_page_guide(model, catalog_state)
    form_fields = set(model.get_edit_handler().get_form_class().base_fields)
    placed = list(_panel_fields(entry["interface"]))
    assert len(placed) == len(set(placed)), f"{model._meta.label}: a control appears twice"
    assert set(placed) | set(entry["form_fields_outside_panels"]) == form_fields
    assert not [f["name"] for f in entry["fields"] if f.get("in_admin_form") is False]
    assert not CATALOG_OWNED_KEYS & set(_all_keys(entry))

    # Inline panels: every one represented, every child field accounted for, in real order.
    handler = model.get_edit_handler()
    real = {path: (panel, formset) for path, panel, formset in _inline_panels(handler, handler.get_form_class())}
    extracted = dict(_state_inlines(entry["inlines"]))
    assert set(extracted) == set(real), f"{model._meta.label}: inline panels differ"
    for path, (panel, formset) in real.items():
        inline = extracted[path]
        names = [f["name"] for f in inline["fields"]]
        placed = list(_panel_fields(inline["interface"]))
        assert names == placed and len(placed) == len(set(placed)), f"{path}: duplicated/misordered"
        assert set(placed) | set(inline["form_fields_outside_panels"]) == set(formset.form.base_fields)
        assert names == list(panel.child_edit_handler.get_form_options().get("fields", [])), f"{path}: order"
        assert len(inline["interface"]) == len(panel.child_edit_handler.children), f"{path}: grouping"
        assert inline["child_model"] == panel.db_field.related_model._meta.label
        assert (inline["min_num"], inline["max_num"]) == (panel.min_num, panel.max_num)
        assert not [f for f in inline["fields"] if f.get("in_admin_form") is False]


def test_content_tab_order(guide):
    content = [f["name"] for f in guide["fields"] if f["location"][:1] == ["Content"]]
    assert content[-4:] == ["intro", "body", "topics", "draft"]


# ----------------------------------------------------------- 2. form-derived facts
def test_form_derived_field_facts(guide):
    assert _field(guide, "intro")["required"] is False
    assert _field(guide, "draft")["help_text"].startswith("Add here your draft notes")
    topics = _field(guide, "topics")
    assert topics["widget"] == "CheckboxSelectMultiple"
    assert topics["relation"]["kind"] == "page" and topics["relation"]["cardinality"] == "many"


# ----------------------------------------------------------- 3. streamfield composition
def test_body_composition(guide):
    body = _field(guide, "body")
    assert body["required"] is False
    sf = body["streamfield"]
    assert [b["name"] for b in sf["blocks"]] == REAL_BLOCK_ORDER                  # definition order
    groups = {b["name"]: b["group"] for b in sf["blocks"]}
    assert (groups["hero"], groups["teaser"], groups["standalone_cta"], groups["logos"]) == \
        ("Text", "Components", "Call to action", "Media")
    assert sf["block_counts"] == {"hero": {"max_num": 1}, "teaser": {"max_num": 6}}
    assert sf["collapsed"] is True


# ----------------------------------------------------------- 4. Page Catalog reuse, no duplication
def test_catalog_facts_referenced_not_duplicated(guide, catalog_state):
    assert not CATALOG_OWNED_KEYS & set(_all_keys(guide))
    assert guide["page_catalog"]["fingerprint"] == catalog_state["pages"]["main.SectionLandingPage"]["fingerprint"]
    rel = _field(guide, "topics")["relation"]
    assert rel["page_catalog_relation"] == "topics->main.TopicPage" and "target" not in rel


def test_relation_not_in_catalog_falls_back_to_own_target(catalog_state):
    state = json.loads(json.dumps(catalog_state))
    state["pages"]["main.SectionLandingPage"]["structure"]["page_relations"] = []
    rel = _field(extract_page_guide(SectionLandingPage, state), "topics")["relation"]
    assert rel["target"] == "main.TopicPage" and "page_catalog_relation" not in rel


def test_model_missing_from_catalog_state_is_an_error():
    with pytest.raises(ExtractionError):
        extract_page_guide(SectionLandingPage, {"pages": {}})


# ----------------------------------------------------------- 5. robustness / detection
def test_unknown_panel_class_is_custom_not_an_error():
    class OddPanel(Panel):
        pass
    assert _panel_type(OddPanel(), parent_is_tabs=False) == "custom"


def test_project_override_detection():
    prefixes = _project_module_prefixes()
    assert "documentation" in prefixes and "main" in prefixes

    class Framework:
        def clean(self):
            pass
    Framework.__module__ = "django.forms.forms"

    class Project(Framework):
        def clean(self):
            pass

    class Inherits(Framework):
        pass

    assert _project_override(Project, "clean", prefixes).endswith("Project.clean")
    assert _project_override(Inherits, "clean", prefixes) is None


def test_help_text_whitespace_only_is_normalized():
    assert _help("Upload   an image\n      here.  ") == "Upload an image here."
    assert _help("") is None


def test_non_standard_panel_template_recorded(guide):
    nodes = list(_walk(guide["interface"]))
    publishing = [n for n in nodes if n.get("panel_class", "").endswith("PublishingPanel")]
    assert publishing and publishing[0]["template"].endswith("schedule_publishing_panel.html")
    assert all("template" not in n for n in nodes if "panel_class" not in n)


def test_form_init_indicator_present(guide):
    assert "custom_form_init" in guide["validation"]


def test_population_is_derived_from_catalog_relevance(catalog_state):
    text = (
        "pages:\n"
        "  - model: main.SectionLandingPage\n    name: S\n    category: c\n"
        "    purpose: p\n    choose_when: [x]\n"
        "  - model: main.HomePage\n    admin_relevance: false\n"
        "  - model: main.TopicPage\n    name: T\n"                         # incomplete
        "  - model: main.GonePage\n    name: G\n    category: c\n    purpose: p\n    choose_when: [x]\n"
    )
    labels, problems = resolve_population(parse_catalog(text), catalog_state)
    assert labels == ["main.SectionLandingPage"]
    reasons = dict(problems)
    assert "incomplete" in reasons["main.TopicPage"] and "not in Page Catalog" in reasons["main.GonePage"]
    assert "main.HomePage" not in reasons                                    # exclusion, not a problem


def test_full_state_with_inlines_is_deterministic(catalog_state):
    models = discover_page_models("main")
    assert dump_state(build_state(models, catalog_state)) == dump_state(build_state(models, catalog_state))


def test_state_is_deterministic(catalog_state):
    a = dump_state(build_state([SectionLandingPage], catalog_state))
    b = dump_state(build_state([SectionLandingPage], catalog_state))
    assert a == b


# ----------------------------------------------------------- 6. command
CATALOG_YAML = (
    "pages:\n"
    "  - model: main.SectionLandingPage\n    name: Section Landing\n    category: editorial\n"
    "    purpose: p\n    choose_when: [x]\n"
    "  - model: main.HomePage\n    admin_relevance: false\n"
)


@pytest.fixture
def paths(tmp_path, catalog_state):
    cat = tmp_path / "catalog-state.json"
    cat.write_text(json.dumps(catalog_state))
    yml = tmp_path / "catalog.yaml"
    yml.write_text(CATALOG_YAML)
    return tmp_path / "guide-state.json", cat, yml


def run(paths, *args):
    state, cat, yml = paths
    out = io.StringIO()
    call_command("page_guide_state", "--state-file", str(state), "--catalog-state", str(cat),
                 "--catalog-file", str(yml), *args, stdout=out)
    return out.getvalue()


def test_command_write_check_and_stale(paths):
    with pytest.raises(CommandError) as exc:
        run(paths, "--check")
    assert exc.value.returncode == 1                                     # nothing committed yet
    run(paths)
    assert "current" in run(paths, "--check")
    paths[0].write_text(paths[0].read_text().replace('"Content"', '"Changed"', 1))
    with pytest.raises(CommandError) as exc:
        run(paths, "--check")
    assert exc.value.returncode == 1


def test_command_preview_joins_catalog_facts(paths):
    view = json.loads(run(paths, "--preview"))[0]
    joined = view["page_catalog (referenced, not stored in page guide state)"]
    assert joined["fingerprint_matches"] is True and "parent_page_types" in joined
    assert not paths[0].exists()                                         # preview writes nothing


def test_command_summary_reports_population(paths):
    out = run(paths, "--summary")
    assert "Page Guide population: 1" in out and "main.SectionLandingPage" in out
    assert "Explicit exclusions/problems: 0" in out


def test_command_fails_loudly_on_unresolvable_population(paths):
    paths[2].write_text(CATALOG_YAML + "  - model: main.TopicPage\n    name: T\n")
    with pytest.raises(CommandError) as exc:
        run(paths, "--summary")
    assert exc.value.returncode == 2 and "main.TopicPage" in str(exc.value)


def test_command_bad_input(paths):
    with pytest.raises(CommandError) as exc:
        run(paths, "--model", "main.NoSuchPage")
    assert exc.value.returncode == 2


def test_max_length_comes_from_the_admin_form(guide):
    assert _field(guide, "title")["max_length"] == 255          # Wagtail page title
    assert "max_length" not in _field(guide, "body")             # StreamField: no limit
