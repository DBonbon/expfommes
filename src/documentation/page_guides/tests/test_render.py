# src/documentation/page_guides/tests/test_render.py
"""
Page Guide assembly tests. No database access.

Uses the shipped guidance (guidance/) against state extracted from the running
backend, so the same file validates every real guidance file. Page-specific
assertions use only facts declared in section_landing.py / page_blocks.py.
"""
import io
import json
import re

import pytest
from django.core.management import call_command
from django.core.management.base import CommandError

from documentation.page_catalog.catalog import parse_catalog
from documentation.page_catalog.inventory import build_inventory, build_snapshot, discover_page_models
from documentation.page_guides.guidance import Guidance, GuidanceError, load_guidance, validate_guidance
from documentation.page_guides.render import Renderer
from documentation.page_guides.state import build_state, dump_state

SLP = "main.SectionLandingPage"
CATALOG_YAML = """pages:
  - model: main.SectionLandingPage
    name: Section Landing
    category: editorial
    purpose: >
      A homepage-like entry point for a section or branch of the site.
    choose_when: [x]
    do_not_choose_when:
      - The page is primarily one explanatory text; use Section Content.
  - model: main.TopicPage
    name: Topic
    category: knowledge
    purpose: p
    choose_when: [x]
"""


@pytest.fixture(scope="module")
def states():
    catalog_state = build_snapshot(build_inventory("main"), "main")
    guide_state = build_state(discover_page_models("main"), catalog_state)
    return guide_state, catalog_state


@pytest.fixture(scope="module")
def guidance():
    return load_guidance()


@pytest.fixture(scope="module")
def files(states, guidance):
    guide_state, catalog_state = states
    return Renderer(guide_state, catalog_state, parse_catalog(CATALOG_YAML).entries, guidance).render_all()


@pytest.fixture(scope="module")
def page(states, guidance):
    guide_state, catalog_state = states
    renderer = Renderer(guide_state, catalog_state, parse_catalog(CATALOG_YAML).entries, guidance)
    return renderer.render_page(SLP)


def _sections(md, level="## "):
    return [line[len(level):] for line in md.splitlines() if line.startswith(level)]


# ------------------------------------------------------------------ guidance validation
def test_shipped_guidance_validates_against_real_state(states, guidance):
    validate_guidance(guidance, *states)          # raises on any unknown field/tab/reference
    assert SLP in guidance.pages


@pytest.mark.parametrize("mutation, message", [
    (lambda g: g.pages[SLP]["fields"].update({"no_such_field": {"text": "x"}}), "no_such_field"),
    (lambda g: g.pages[SLP]["tabs"].update({"Nowhere": {"see": ["shared:seo"]}}), "Nowhere"),
    (lambda g: g.pages[SLP]["fields"]["topics"].update({"see": ["shared:missing"]}), "shared:missing"),
    (lambda g: g.pages[SLP]["fields"]["topics"].update({"see": ["page:main.NoPage"]}), "page:main.NoPage"),
    (lambda g: g.pages[SLP]["fields"]["topics"].update({"limit": 3}), "unknown keys"),
    (lambda g: g.pages[SLP].pop("tier"), "tier"),
    (lambda g: g.pages[SLP].update({"inlines": {"no_such_inline": {"text": "x"}}}), "no_such_inline"),
])
def test_invalid_guidance_is_rejected(states, mutation, message):
    guidance = load_guidance()
    mutation(guidance)
    with pytest.raises(GuidanceError, match=re.escape(message)):
        validate_guidance(guidance, *states)


# ------------------------------------------------------------------ reader structure
def test_sections_mirror_real_tabs(page, states):
    tabs = [t["heading"] for t in states[0]["pages"][SLP]["interface"]]
    sections = _sections(page)
    assert [s for s in sections if s in tabs] == tabs
    assert sections[-2:] == ["Page location", "Related guidance"]


def test_content_fields_in_panel_order(page):
    content = page.split("## Content", 1)[1].split("\n## ", 1)[0]
    assert _sections(content, "### ")[-4:] == ["Intro", "Body", "Topics", "Draft"]


def test_body_composition_and_limits_are_derived(page, states):
    body = page.split("### Body", 1)[1].split("\n### ", 1)[0]
    sf = next(f for f in states[0]["pages"][SLP]["fields"] if f["name"] == "body")["streamfield"]
    for block in sf["blocks"]:
        assert block["label"] in body and f"**{block['group']}:**" in body
    assert "at most 1 Hero block" in body and "at most 6 Teaser blocks" in body
    assert "Block Guide" in body


def test_shared_tabs_reference_instead_of_repeat(page):
    seo = page.split("## SEO", 1)[1].split("\n## ", 1)[0]
    settings = page.split("## Settings", 1)[1].split("\n## ", 1)[0]
    assert "(../shared/seo.md)" in seo and "(../shared/settings.md)" in settings
    assert "### Is nav group" in settings and "first live child" in settings
    assert "###" not in seo                         # no bespoke SEO explanations


def test_topics_and_draft_guidance(page, files):
    assert "select any number of Topic pages" in page
    assert "(../shared/topics.md)" in page and "(../shared/draft.md)" in page
    assert "existing Topic pages" in files["shared/topics.md"]
    assert "never published" in files["shared/draft.md"]


def test_page_location_from_catalog_state(page, states):
    location = page.split("## Page location", 1)[1].split("\n## ", 1)[0]
    assert "Add child page" in location and "can be created beneath:" in location
    assert "Section Landing" in location           # allowed as its own parent (section_landing.py)


def test_no_implementation_details(page, files):
    assert not re.search(r"\bmain\.|\bwagtail|[A-Z][a-z]+Page\b|Widget|Input\b|Field\b|_", page)
    for name, text in files.items():
        if name.endswith(".md"):
            leak = re.search(r"\bmain\.\w+|\bwagtail\w*|\b[A-Z][a-z]+Page\b|\b[a-z]+_[a-z_]+\b", text)
            assert not leak, f"{name}: implementation name {leak.group(0)!r}"


def test_every_guidance_file_renders_with_resolvable_links(files, guidance):
    manifest = json.loads(files["pages.json"])
    assert len(manifest) == len(guidance.pages)
    assert {page["model"] for page in manifest.values()} == set(guidance.pages)
    for slug_, page in manifest.items():
        assert f"{slug_}.md" in files and page["tier"] in ("content", "governance", "advanced")
    for name, text in files.items():
        for target in re.findall(r"\]\(([^)]+)\)", text):
            expected = "shared/" + target[len("../shared/"):] if target.startswith("../shared/") else target
            assert expected in files, f"{name}: broken link {target}"


def test_shared_texts_have_title_and_human_body(files, guidance):
    for uid, unit in guidance.shared.items():
        if unit.get("status") == "planned":
            assert f"shared/{uid}.md" not in files
        else:
            assert files[f"shared/{uid}.md"].startswith(f"# {unit['title']}\n\n")


def test_choices_and_inline_guidance_are_rendered(states, guidance):
    guide_state, catalog_state = states
    renderer = Renderer(guide_state, catalog_state, {}, guidance)
    field = {"name": "x", "label": "X", "required": True, "widget": "Select",
             "choices": [["", "---------"], ["must", "Must"], ["may", "May"]], "default": "must"}
    section = "\n".join(renderer.field_section(field, {}))
    assert "Options: Must, May." in section and "default: Must" in section and "-----" not in section
    inline = {"relation": "r", "label": "Entries", "can_order": True, "fields": []}
    text = "\n".join(renderer.inline_section(inline, {"text": "Why.", "see": ["shared:footnotes"]}))
    assert "Why." in text and "(../shared/footnotes.md)" in text


def test_deterministic(states, guidance):
    make = lambda: Renderer(states[0], states[1], parse_catalog(CATALOG_YAML).entries, guidance).render_all()  # noqa: E731
    assert make() == make()


def test_inline_lists_follow_panel_order():
    def field(name):
        return {"name": name, "label": name.title(), "location": ["Content"], "required": False}
    entry = {"interface": [{"type": "tab", "heading": "Content", "children": [
                 {"type": "field", "field": "first"}, {"type": "inline", "relation": "rows"},
                 {"type": "field", "field": "last"}]}],
             "fields": [field("first"), field("last")],
             "inlines": [{"relation": "rows", "label": "Rows", "location": ["Content"], "fields": []}]}
    record = {"display_name": "Sample", "fingerprint": "f", "structure": {
        "is_creatable": True, "parent_page_types": [], "subpage_types": []}}
    guidance = Guidance(pages={"x.SamplePage": {"model": "x.SamplePage", "tier": "content"}})
    md = Renderer({"pages": {"x.SamplePage": entry}}, {"pages": {"x.SamplePage": record}}, {}, guidance).render_page("x.SamplePage")
    assert _sections(md, "### ") == ["First", "Rows", "Last"]
    assert "beneath a Sample page" in md                     # page name intact after the loop


# ------------------------------------------------------------------ command
@pytest.fixture
def cmd(tmp_path, states):
    guide_state, catalog_state = states
    (tmp_path / "guide.json").write_text(dump_state(guide_state))
    (tmp_path / "cat.json").write_text(json.dumps(catalog_state))
    (tmp_path / "catalog.yaml").write_text(CATALOG_YAML)

    def run(*args):
        out = io.StringIO()
        call_command("render_page_guides", "--out-dir", str(tmp_path / "out"),
                     "--guide-state", str(tmp_path / "guide.json"), "--catalog-state", str(tmp_path / "cat.json"),
                     "--catalog-file", str(tmp_path / "catalog.yaml"), *args, stdout=out)
        return out.getvalue()
    run.dir = tmp_path
    return run


def test_command_writes_and_checks(cmd):
    with pytest.raises(CommandError) as exc:
        cmd("--check")
    assert exc.value.returncode == 1
    cmd()
    assert (cmd.dir / "out" / "section-landing.md").exists()
    assert (cmd.dir / "out" / "shared" / "seo.md").exists()
    assert (cmd.dir / "out" / "pages.json").exists()
    assert not (cmd.dir / "out" / "shared" / "block-guide.md").exists()      # planned unit
    assert "current" in cmd("--check")
    (cmd.dir / "out" / "README.txt").write_text("not managed")                 # left alone
    (cmd.dir / "out" / "old-guide.md").write_text("stale")                     # removed
    cmd()
    assert (cmd.dir / "out" / "README.txt").exists() and not (cmd.dir / "out" / "old-guide.md").exists()
    (cmd.dir / "out" / "pages.json").write_text("{}")
    with pytest.raises(CommandError) as exc:
        cmd("--check")
    assert exc.value.returncode == 1
    cmd()
    (cmd.dir / "out" / "section-landing.md").write_text("edited")
    with pytest.raises(CommandError) as exc:
        cmd("--check")
    assert exc.value.returncode == 1


def test_command_refuses_stale_state(cmd):
    state = json.loads((cmd.dir / "guide.json").read_text())
    state["pages"][SLP]["page_catalog"]["fingerprint"] = "000000000000"
    (cmd.dir / "guide.json").write_text(json.dumps(state))
    with pytest.raises(CommandError) as exc:
        cmd()
    assert exc.value.returncode == 2 and "page_guide_state" in str(exc.value)


def test_short_length_limits_are_shown():
    renderer = Renderer({"pages": {}}, {"pages": {}}, {}, load_guidance())
    summary = renderer.meta({"required": True, "widget": "TextInput", "max_length": 300})
    code = renderer.meta({"required": True, "widget": "TextInput", "max_length": 20})
    generic = renderer.meta({"required": True, "widget": "TextInput", "max_length": 255})
    assert "up to 300 characters" in summary and "up to 20 characters" in code
    assert "characters" not in generic
