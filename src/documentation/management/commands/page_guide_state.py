# src/documentation/management/commands/page_guide_state.py
import json
from pathlib import Path

from django.apps import apps
from django.core.management.base import BaseCommand, CommandError

from documentation import page_catalog, page_guides
from documentation.page_catalog.catalog import CatalogFormatError, load_catalog
from documentation.page_guides.extract import ExtractionError
from documentation.page_guides.state import build_state, dump_state, preview, resolve_population, summarize

EXIT_STALE = 1
EXIT_USAGE = 2


class Command(BaseCommand):
    """
    Page Guide backend state (Administrator Guide, component 3).

        manage.py page_guide_state                       # write page_guides/backend-state.json
        manage.py page_guide_state --check               # read-only: is the committed state current?
        manage.py page_guide_state --preview             # read-only: joined view incl. Page Catalog facts
        manage.py page_guide_state --summary             # read-only: population, indicators, gaps
        manage.py page_guide_state --model main.X        # restrict to given models

    Population: Page Catalog entries with admin_relevance true (catalog.yaml).

    Exit codes: 0 ok, 1 committed state stale/missing (--check), 2 usage/configuration error.
    """

    help = "Extract the administrator-facing editing surface of page models (Page Guides)."

    def add_arguments(self, parser):
        mode = parser.add_mutually_exclusive_group()
        mode.add_argument("--check", action="store_true", help="Read-only: compare with committed state.")
        mode.add_argument("--preview", action="store_true", help="Read-only: print joined preview JSON.")
        mode.add_argument("--summary", action="store_true", help="Read-only: population, indicators, gaps.")
        parser.add_argument("--model", action="append", metavar="MODEL",
                            help="Page model label (repeatable). Default: all catalog-relevant pages.")
        parser.add_argument("--state-file", help="Override page_guides/backend-state.json (tests).")
        parser.add_argument("--catalog-state", help="Override page_catalog/backend-state.json (tests).")
        parser.add_argument("--catalog-file", help="Override page_catalog/catalog.yaml (tests).")

    def handle(self, *args, **options):
        catalog_dir = Path(page_catalog.__file__).resolve().parent
        state_path = Path(options["state_file"] or Path(page_guides.__file__).resolve().parent / "backend-state.json")
        catalog_state_path = Path(options["catalog_state"] or catalog_dir / "backend-state.json")

        if not catalog_state_path.exists():
            raise CommandError(f"{catalog_state_path} missing; run check_page_catalog first.", returncode=EXIT_USAGE)
        catalog_state = json.loads(catalog_state_path.read_text(encoding="utf-8"))

        try:
            catalog = load_catalog(Path(options["catalog_file"] or catalog_dir / "catalog.yaml"))
        except CatalogFormatError as exc:
            raise CommandError(str(exc), returncode=EXIT_USAGE) from exc
        population, problems = resolve_population(catalog, catalog_state)
        if problems:
            raise CommandError("Page Guide population cannot be resolved:\n" + "\n".join(
                f"  {label}: {reason}" for label, reason in problems), returncode=EXIT_USAGE)
        labels = options["model"] or population
        if not labels:
            raise CommandError("No administrator-relevant pages in catalog.yaml.", returncode=EXIT_USAGE)

        models = []
        for label in labels:
            try:
                models.append(apps.get_model(label))
            except (LookupError, ValueError) as exc:
                raise CommandError(f"Unknown model {label}: {exc}", returncode=EXIT_USAGE) from exc

        previous = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else None
        # Full-population runs rebuild from scratch, so pages leaving the population drop out.
        try:
            state = build_state(models, catalog_state, previous if options["model"] else None)
        except ExtractionError as exc:
            raise CommandError(str(exc), returncode=EXIT_USAGE) from exc

        if options["summary"]:
            self.stdout.write(summarize(state, [m._meta.label for m in models], problems))
            return

        if options["preview"]:
            views = [preview(state["pages"][m._meta.label], catalog_state, catalog.entries) for m in models]
            self.stdout.write(json.dumps(views, indent=2, ensure_ascii=False))
            return

        text = dump_state(state)
        if options["check"]:
            current = state_path.read_text(encoding="utf-8") if state_path.exists() else None
            if current != text:
                raise CommandError(f"{state_path} is missing or stale; run page_guide_state and commit.",
                                   returncode=EXIT_STALE)
            self.stdout.write("Page Guide state is current.")
            return

        state_path.write_text(text, encoding="utf-8")
        self.stdout.write(f"Wrote {state_path}: {len(models)} page type(s).")
