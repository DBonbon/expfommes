"""Frontend-sync pipeline (D-075): the saved backend manifest must match the code.

When this fails, a page model, serializer or StreamField changed without a re-sync:
run src/scripts/sync-backend-context.sh (WSL), commit the new manifest, then run
`npm run parity` in frontend/. No database needed.
"""
import io
import json

import pytest
from django.core.management import call_command
from django.core.management.base import CommandError

from teki.management.commands.export_manifest import DEFAULT_OUT


def test_saved_manifest_matches_code():
    call_command("export_manifest", "--check", stdout=io.StringIO())


def test_manifest_carries_page_kind_and_block_classes(tmp_path):
    out = tmp_path / "manifest.json"
    call_command("export_manifest", f"--out={out}", stdout=io.StringIO())
    pages = {p["model"]: p for p in json.loads(out.read_text(encoding="utf-8"))["pages"]}

    assert pages["ArticlePage"]["page_kind"] == "content"
    assert pages["DirectoryPage"]["page_kind"] == ""  # nav-only, no kind (D-071)
    body = next(f for f in pages["SectionContentPage"]["fields"] if f["name"] == "body")
    assert body["block_classes"]["cta"] == "CTABlock"


def test_check_fails_on_drift_and_write_skips_unchanged(tmp_path):
    out = tmp_path / "manifest.json"
    call_command("export_manifest", f"--out={out}", stdout=io.StringIO())
    first = out.read_text(encoding="utf-8")

    msg = io.StringIO()
    call_command("export_manifest", f"--out={out}", stdout=msg)
    assert "unchanged" in msg.getvalue()
    assert out.read_text(encoding="utf-8") == first  # timestamp not rewritten

    data = json.loads(first)
    data["pages"] = data["pages"][1:]
    out.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(CommandError, match="out of date"):
        call_command("export_manifest", f"--out={out}", "--check", stdout=io.StringIO())


def test_default_path_is_src_meta_upload():
    assert DEFAULT_OUT.parts[-3:] == ("meta", "upload", "backend-manifest.json")
