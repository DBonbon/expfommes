# src/documentation/management/commands/render_page_guides.py
import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError

from documentation import page_catalog, page_guides
from documentation.page_catalog.catalog import CatalogFormatError, load_catalog
from documentation.page_guides.guidance import GUIDANCE_DIR, GuidanceError, load_guidance, validate_guidance
from documentation.page_guides.render import Renderer

EXIT_STALE = 1
EXIT_USAGE = 2


def _managed(out_dir):
    """Files this command owns in the output folder: every .md file and pages.json."""
    if not out_dir.exists():
        return []
    return [p for p in out_dir.rglob("*") if p.is_file() and (p.suffix == ".md" or p.name == "pages.json")]


class Command(BaseCommand):
    """
    Render reader-facing Page Guides from committed state + human guidance.

        manage.py render_page_guides           # write page_guides/assembled/ (read by the guide app)
        manage.py render_page_guides --check   # read-only: assembled output current?

    Inputs: page_guides/backend-state.json, page_catalog/backend-state.json,
    page_catalog/catalog.yaml, page_guides/guidance/. Pages rendered: those with
    a guidance file. Exit codes: 0 ok, 1 rendered output stale, 2 input error.
    """

    help = "Render Page Guides (Administrator Guide, component 3)."

    def add_arguments(self, parser):
        parser.add_argument("--check", action="store_true", help="Read-only: compare with committed output.")
        parser.add_argument("--out-dir", help="Override page_guides/assembled (tests).")
        parser.add_argument("--guide-state", help="Override page_guides/backend-state.json (tests).")
        parser.add_argument("--catalog-state", help="Override page_catalog/backend-state.json (tests).")
        parser.add_argument("--catalog-file", help="Override page_catalog/catalog.yaml (tests).")
        parser.add_argument("--guidance-dir", help="Override page_guides/guidance (tests).")

    def handle(self, *args, **options):
        guides_dir = Path(page_guides.__file__).resolve().parent
        catalog_dir = Path(page_catalog.__file__).resolve().parent
        out_dir = Path(options["out_dir"] or guides_dir / "assembled")
        paths = {
            "guide": Path(options["guide_state"] or guides_dir / "backend-state.json"),
            "catalog_state": Path(options["catalog_state"] or catalog_dir / "backend-state.json"),
        }
        for label, path in paths.items():
            if not path.exists():
                raise CommandError(f"{path} missing.", returncode=EXIT_USAGE)
        guide_state = json.loads(paths["guide"].read_text(encoding="utf-8"))
        catalog_state = json.loads(paths["catalog_state"].read_text(encoding="utf-8"))
        try:
            catalog = load_catalog(Path(options["catalog_file"] or catalog_dir / "catalog.yaml"))
            guidance = load_guidance(options["guidance_dir"] or GUIDANCE_DIR)
            validate_guidance(guidance, guide_state, catalog_state)
        except (CatalogFormatError, GuidanceError) as exc:
            raise CommandError(str(exc), returncode=EXIT_USAGE) from exc

        stale = [l for l in guidance.pages
                 if guide_state["pages"][l]["page_catalog"]["fingerprint"] != catalog_state["pages"][l]["fingerprint"]]
        if stale:
            raise CommandError("Page Guide state does not match the Page Catalog state for "
                               f"{', '.join(stale)}; run page_guide_state first.", returncode=EXIT_USAGE)

        files = Renderer(guide_state, catalog_state, catalog.entries, guidance).render_all()

        if options["check"]:
            existing = {p.relative_to(out_dir).as_posix() for p in _managed(out_dir)}
            differs = sorted(rel for rel, text in files.items()
                             if not (out_dir / rel).exists() or (out_dir / rel).read_text(encoding="utf-8") != text)
            extra = sorted(existing - set(files))
            if differs or extra:
                raise CommandError(f"Rendered Page Guides are stale: {', '.join(differs + extra)}. "
                                   "Run render_page_guides and commit.", returncode=EXIT_STALE)
            self.stdout.write(f"Rendered Page Guides are current ({len(files)} file(s)).")
            return

        out_dir.mkdir(parents=True, exist_ok=True)
        for old in _managed(out_dir):
            if old.relative_to(out_dir).as_posix() not in files:
                old.unlink()
        for rel, text in files.items():
            (out_dir / rel).parent.mkdir(parents=True, exist_ok=True)
            (out_dir / rel).write_text(text, encoding="utf-8")
        self.stdout.write(f"Wrote {len(files)} file(s) to {out_dir}: {', '.join(sorted(files))}.")
