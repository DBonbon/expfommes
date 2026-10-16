# src/documentation/tests/test_block_guide.py
"""Block Guide facts: extraction from blocks, the real page models, and the command. No database."""
import io
import json

import pytest
from django.core.management import call_command
from django.core.management.base import CommandError
from wagtail import blocks

from documentation.block_guide.extract import build_state, describe, dump_state, render_list


# ------------------------------------------------------------------ describe(), on blocks made here
class Card(blocks.StructBlock):
    title = blocks.CharBlock(max_length=40, help_text="Short title")
    style = blocks.ChoiceBlock(choices=[("a", "Plain"), ("b", "Bold")], required=False)
    links = blocks.ListBlock(blocks.URLBlock(), min_num=1)
    inner = blocks.StructBlock([("note", blocks.TextBlock())])


def test_describe_struct_fields_choices_lists_and_nesting():
    facts = describe(Card())
    assert facts["kind"] == "group of fields"
    fields = facts["fields"]
    assert fields["title"] == {"label": "Title", "kind": "text", "class": fields["title"]["class"],
                               "required": True, "help_text": "Short title", "max_length": 40}
    assert fields["style"]["choices"] == ["Plain", "Bold"] and fields["style"]["required"] is False
    assert fields["links"]["kind"] == "list" and fields["links"]["item"]["kind"] == "web address"
    assert fields["links"]["min_num"] == 1
    assert fields["inner"]["fields"]["note"]["kind"] == "text area"


def test_describe_stops_at_the_nesting_depth():
    deep = blocks.StructBlock([("a", blocks.StructBlock([("b", blocks.StructBlock([("c", blocks.CharBlock())]))]))])
    assert "fields" not in describe(deep)["fields"]["a"]["fields"]["b"]


# ------------------------------------------------------------------ the real page models (facts read from main/)
@pytest.fixture(scope="module")
def state():
    return build_state("main")


def _by_name(state, name, page):
    return [b for b in state["blocks"].values()
            if b["name"] == name and any(u["page"] == page for u in b["used_by"])]


def test_article_blocks_are_listed(state):
    for name in ("paragraph", "carousel_image", "image_text"):
        assert _by_name(state, name, "main.ArticlePage"), name


def test_member_page_hero_carries_its_limit(state):
    hero = _by_name(state, "hero", "main.MemberPage")
    assert hero
    use = next(u for u in hero[0]["used_by"] if u["page"] == "main.MemberPage")
    assert use["limits"] == {"max_num": 1}


def test_ids_are_unique_and_output_is_deterministic(state):
    assert len(state["blocks"]) == len(set(state["blocks"]))
    assert dump_state(build_state("main")) == dump_state(state)
    assert render_list(state).startswith("# Block list (generated)")


# ------------------------------------------------------------------ command
def test_command_writes_then_checks(tmp_path):
    def run(*args):
        out = io.StringIO()
        call_command("block_guide_state", "--out-dir", str(tmp_path), *args, stdout=out, stderr=io.StringIO())
        return out.getvalue()
    with pytest.raises(CommandError) as exc:
        run("--check")
    assert exc.value.returncode == 1
    run()
    assert json.loads((tmp_path / "backend-state.json").read_text())["blocks"]
    assert "current" in run("--check")
    (tmp_path / "block-list.md").write_text("edited")
    with pytest.raises(CommandError):
        run("--check")
