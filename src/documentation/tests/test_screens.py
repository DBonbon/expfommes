# src/documentation/tests/test_screens.py
"""Guide screenshots: shots.yaml validation, the build check, and shot references. No database."""
import copy
import io

import pytest
from django.core.management.base import CommandError

from documentation import admin_views
from documentation.management.commands import build_admin_guide
from documentation.screens import spec as screens

SPEC = {
    "accounts": {"member": {"username": "guide-member"}},
    "scenes": {
        "base": {"account": "member", "pages": [
            {"key": "a1", "type": "main.ArticlePage", "title": "One"},
            {"copy_of": "a1", "copies": [{"title": "Two", "key": "a2"}]},
        ]},
        "more": {"account": "member", "extends": ["base"], "pages": [
            {"key": "idx", "type": "main.SectionIndexPage", "title": "Index", "parent": "a2"},
        ]},
    },
    "shots": {
        "S1-01": {"title": "t", "alt": "a", "account": "member", "scene": "more", "open": "/wt/cms/pages/{idx}/"},
        "S1-02": {"title": "t", "alt": "a", "account": "member", "open": "/wt/cms/", "draft": True},
    },
}


def spec():
    return copy.deepcopy(SPEC)


# ------------------------------------------------------------------ shots.yaml
def test_shipped_shot_list_is_valid():
    assert screens.validate(screens.load()) == []


def test_anonymous_frontend_shot_and_scene_images_are_valid():
    s = spec()
    s["scenes"]["base"]["images"] = [{"key": "photo", "file": "photo.jpg", "title": "Photo"}]
    s["scenes"]["base"]["pages"][0]["fields"] = {"cover_image": "@photo"}
    s["shots"]["S1-03"] = {"title": "t", "alt": "a", "account": "anonymous", "site": "frontend",
                           "scene": "base", "open": "{url_a1}", "hide": ["footer"], "draft": True}
    assert screens.validate(s) == []


def test_example_spec_is_valid_and_extends_in_order():
    assert screens.validate(spec()) == []
    assert screens.scene_order(spec(), "more") == ["base", "more"]


@pytest.mark.parametrize("mutate, message", [
    (lambda s: s["shots"]["S1-01"].update({"size": 3}), "unknown keys"),
    (lambda s: s["shots"]["S1-01"].update({"account": "nobody"}), "account 'nobody'"),
    (lambda s: s["shots"]["S1-01"].update({"scene": "nowhere"}), "scene 'nowhere'"),
    (lambda s: s["shots"]["S1-01"].pop("alt"), "missing alt"),
    (lambda s: s["shots"]["S1-01"].update({"steps": [{"jump": "x"}]}), "steps[0]"),
    (lambda s: s["shots"].update({"bad id": s["shots"]["S1-02"]}), "letters, digits and hyphens"),
    (lambda s: s["scenes"]["base"]["pages"][1].update({"copy_of": "zz"}), "copy_of 'zz'"),
    (lambda s: s["scenes"]["base"]["pages"][0].update({"parent": "later"}), "parent 'later'"),
    (lambda s: s["scenes"]["more"].update({"extends": ["ghost"]}), "extends unknown scene 'ghost'"),
    (lambda s: s["scenes"]["base"].update({"extends": ["more"]}), "loops back"),
    (lambda s: s["shots"]["S1-01"].update({"site": "mobile"}), "site must be one of"),
    (lambda s: s["shots"]["S1-01"].update({"hide": "footer"}), "`hide` must be a list"),
    (lambda s: s["scenes"]["base"].update({"images": [{"key": "img"}]}), "either file"),
    (lambda s: s["scenes"]["base"].update({"member_page": {"titel": "x"}}), "member_page: unknown keys"),
    (lambda s: s["shots"]["S1-01"].update({"steps": [{"type": {"#x": "y"}}, {"select": {"#s": "a"}}]}) or
     s["shots"]["S1-01"].update({"steps": [{"drag": "x"}]}), "steps[0]"),
])
def test_invalid_spec_is_reported(mutate, message):
    s = spec()
    mutate(s)
    assert any(message in e for e in screens.validate(s)), screens.validate(s)


# ------------------------------------------------------------------ build check
@pytest.fixture
def app(tmp_path):
    (tmp_path / "wagtail" / "adapted").mkdir(parents=True)
    (tmp_path / "png").mkdir()
    return tmp_path


def _guide(app, text):
    (app / "wagtail" / "adapted" / "unit.md").write_text(text, encoding="utf-8")


def _png(app, shot_id):
    (app / "png" / f"{shot_id}.png").write_bytes(b"png")


def test_check_passes_when_used_shots_have_pictures(app):
    _guide(app, "Intro ![Pages list](shot:S1-01)")
    _png(app, "S1-01")
    errors, notes = screens.check(spec(), app, app / "png")
    assert errors == [] and notes == ["shot S1-02 is a draft, no picture yet"]


@pytest.mark.parametrize("setup, message", [
    (lambda app: _guide(app, "![x](shot:S9-99)"), "unknown shot 'S9-99'"),
    (lambda app: _guide(app, "![x](shot:S1-01)"), "has no picture"),
    (lambda app: _guide(app, "nothing"), "S1-01 is not used by any guide"),
    (lambda app: (_guide(app, "![x](shot:S1-01)"), _png(app, "S1-01"), _png(app, "OLD")), "OLD.png has no entry"),
])
def test_check_reports_problems(app, setup, message):
    setup(app)
    errors, _ = screens.check(spec(), app, app / "png")
    assert any(message in e for e in errors), errors


def test_build_step_fails_on_problems(monkeypatch):
    monkeypatch.setattr(screens, "check", lambda s: (["shot X is not used by any guide"], []))
    with pytest.raises(CommandError, match="not used"):
        build_admin_guide._screenshots(True, io.StringIO())


def test_screenshots_is_the_last_build_step():
    assert build_admin_guide.STEPS[-1][0] == "Screenshots"


# ------------------------------------------------------------------ references in the guide
def test_reference_becomes_static_picture(monkeypatch, tmp_path):
    monkeypatch.setattr(screens, "PNG_DIR", tmp_path)
    (tmp_path / "S1-01.png").write_bytes(b"png")
    out = admin_views._resolve_shots("![Pages list](shot:S1-01) and ![Gone](shot:S1-09)")
    assert "![Pages list](/static/documentation/screens/S1-01.png)" in out
    assert '*[picture missing: S1-09 — "Gone"]*' in out
