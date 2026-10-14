# src/documentation/tests/test_navigation.py
"""Administrator Guide navigation and build command. No database access."""
import io
import json

import pytest
from django.core.management import call_command
from django.core.management.base import CommandError

from documentation import navigation
from documentation.management.commands import build_admin_guide


# ------------------------------------------------------------------ shipped navigation
def test_shipped_navigation_is_complete_and_valid():
    sections = navigation.load()
    assert navigation.validate(sections) == []
    assert [s["key"] for s in sections] == ["getting-started", "how-to", "what-to-create", "concepts"]


def test_shipped_navigation_lists_every_page_guide_once():
    entries = [e for s in navigation.resolve(navigation.load()) for g in s["groups"] for e in g["entries"]]
    pages = [e["slug"] for e in entries if e["kind"] == "page"]
    assert sorted(pages) == sorted(navigation.page_manifest())
    assert len(pages) == len(set(pages))


# ------------------------------------------------------------------ validation rules
@pytest.fixture
def dirs(tmp_path):
    guides, wagtail, stories = tmp_path / "assembled", tmp_path / "adapted", tmp_path / "getting_started"
    (guides / "shared").mkdir(parents=True)
    wagtail.mkdir()
    stories.mkdir()
    (stories / "first-article.md").write_text("# Add your first article\n")
    (guides / "pages.json").write_text(json.dumps({
        "alpha": {"title": "Alpha", "tier": "content"},
        "beta": {"title": "Beta", "tier": "governance"}}))
    for slug in ("alpha", "beta"):
        (guides / f"{slug}.md").write_text(f"# {slug.title()}\n")
    (guides / "shared" / "seo.md").write_text("# SEO\n")
    (wagtail / "pages.md").write_text("# Working with pages\n")
    return guides, wagtail, stories


def section(*items, key="s"):
    return {"key": key, "title": "S", "intro": "Intro.", "groups": [{"items": list(items)}]}


def test_valid_navigation_resolves(dirs):
    nav = [section("story:first-article", "wagtail:pages", "pages:content", "page:beta", "shared:seo",
                   {"planned": "Later"})]
    assert navigation.validate(nav, *dirs) == []
    titles = [e["title"] for e in navigation.resolve(nav, *dirs)[0]["groups"][0]["entries"]]
    assert titles == ["Add your first article", "Working with pages", "Alpha", "Beta", "SEO", "Later"]


@pytest.mark.parametrize("nav, message", [
    ([section("story:first-article", "wagtail:pages", "pages:content")], "not in the navigation: beta"),
    ([section("wagtail:pages", "pages:content", "page:beta")], "stories not in the navigation: first-article"),
    ([section("story:first-article", "story:nope", "wagtail:pages", "pages:content", "page:beta")],
     "unknown item 'story:nope'"),
    ([section("wagtail:pages", "pages:content", "page:beta", "page:gamma")], "unknown item 'page:gamma'"),
    ([section("pages:content", "page:beta")], "Wagtail-basics units not in the navigation: pages"),
    ([section("wagtail:pages", "pages:content", "page:beta", "shared:missing")], "unknown item 'shared:missing'"),
    ([section("wagtail:pages", "pages:content", "page:beta", "page:beta")], "listed twice"),
    ([section("wagtail:pages", "pages:content", "page:beta"), section(key="s")], "duplicate key"),
    ([{"key": "s", "title": "S", "groups": []}], "missing `intro`"),
])
def test_invalid_navigation_is_reported(dirs, nav, message):
    assert any(message in e for e in navigation.validate(nav, *dirs)), navigation.validate(nav, *dirs)


# ------------------------------------------------------------------ build command
def test_build_runs_steps_in_order_and_passes_check(monkeypatch):
    calls = []
    steps = [(t, (lambda t: lambda check, out: calls.append((t, check)))(t)) for t in ("a", "b", "c")]
    monkeypatch.setattr(build_admin_guide, "STEPS", steps)
    out = io.StringIO()
    call_command("build_admin_guide", "--check", stdout=out, stderr=io.StringIO())
    assert calls == [("a", True), ("b", True), ("c", True)]
    assert "all checks passed" in out.getvalue()


def test_build_stops_at_first_failure(monkeypatch):
    calls = []

    def fail(check, out):
        raise CommandError("broken", returncode=1)

    monkeypatch.setattr(build_admin_guide, "STEPS", [
        ("a", lambda check, out: calls.append("a")), ("b", fail), ("c", lambda check, out: calls.append("c"))])
    out = io.StringIO()
    with pytest.raises(CommandError) as exc:
        call_command("build_admin_guide", stdout=out, stderr=io.StringIO())
    assert calls == ["a"] and exc.value.returncode == 1 and "Step 2 (b)" in str(exc.value)


def test_navigation_step_reports_problems(monkeypatch):
    monkeypatch.setattr(navigation, "validate", lambda sections: ["something wrong"])
    out = io.StringIO()
    with pytest.raises(CommandError, match="something wrong"):
        build_admin_guide._navigation(True, out)
