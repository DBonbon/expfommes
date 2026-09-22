# src/documentation/management/commands/check_page_catalog.py
import json
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from documentation import page_catalog
from documentation.page_catalog.catalog import (
    CatalogFormatError,
    CatalogWriteError,
    check_references,
    load_catalog,
    parse_catalog,
    set_reviewed_fingerprint,
)
from documentation.page_catalog.decisions import parse_decisions
from documentation.page_catalog.inventory import build_inventory, build_snapshot, dump_snapshot
from documentation.page_catalog.reconcile import reconcile
from documentation.page_catalog.report import render_report

EXIT_COVERAGE = 1
EXIT_USAGE = 2


class Command(BaseCommand):
    """
    Page Catalog drift monitor (Administrator Guide, component 2).

    Examples:

        manage.py check_page_catalog                    # regenerate state + report (local)
        manage.py check_page_catalog --check            # read-only, for CI
        manage.py check_page_catalog --baseline         # one-time adoption
        manage.py check_page_catalog --mark-reviewed main.DomainPage

    Exit codes: 0 ok, 1 coverage contract broken, 2 usage/configuration error.
    Never writes human catalog fields.
    """

    help = "Reconcile Wagtail page types with documentation/page-catalog/catalog.yaml."

    def add_arguments(self, parser):
        mode = parser.add_mutually_exclusive_group()
        mode.add_argument("--check", action="store_true",
                          help="Read-only: print the report, write nothing (CI).")
        mode.add_argument("--baseline", action="store_true",
                          help="Set reviewed_fingerprint on relevant entries that have none.")
        mode.add_argument("--mark-reviewed", nargs="+", metavar="MODEL",
                          help="Set reviewed_fingerprint to the current fingerprint, e.g. main.DomainPage.")
        parser.add_argument("--catalog-dir", help="Default: settings.PAGE_CATALOG_DIR or src/documentation/page_catalog.")
        parser.add_argument("--decisions-file", help="Default: src/meta/decisions.md.")
        parser.add_argument("--app-label", default="main")

    # ------------------------------------------------------------------ paths
    PACKAGE_DIR = Path(page_catalog.__file__).resolve().parent   # src/documentation/page_catalog
    SRC_ROOT = PACKAGE_DIR.parents[1]                             # src
    DEFAULT_DECISIONS = SRC_ROOT / "meta" / "decisions.md"

    def _repo_root(self):
        return self.SRC_ROOT  # paths in the report are shown relative to src/

    def _catalog_dir(self, options):
        configured = options["catalog_dir"] or getattr(settings, "PAGE_CATALOG_DIR", None)
        return Path(configured) if configured else self.PACKAGE_DIR

    def _decisions_file(self, options):
        path = Path(options["decisions_file"]) if options["decisions_file"] else self.DEFAULT_DECISIONS
        if path.is_file():
            return path
        if options["decisions_file"]:
            raise CommandError(f"--decisions-file {path} not found.", returncode=EXIT_USAGE)
        return None  # report says "no decision log found"

    # ----------------------------------------------------------------- handle
    def handle(self, *args, **options):
        app_label = options["app_label"]
        catalog_dir = self._catalog_dir(options)
        writing = not options["check"]
        if writing and not catalog_dir.is_dir():
            raise CommandError(
                f"Catalog directory {catalog_dir} does not exist (inside this environment). "
                "Create it in the repository or pass --catalog-dir.", returncode=EXIT_USAGE)
        catalog_path = catalog_dir / "catalog.yaml"
        state_path = catalog_dir / "backend-state.json"
        report_path = catalog_dir / "review-report.md"

        pages = build_inventory(app_label)
        if not pages:
            raise CommandError(f"No Wagtail page models found in app '{app_label}'.", returncode=EXIT_USAGE)

        try:
            catalog = load_catalog(catalog_path)
            if options["baseline"] or options["mark_reviewed"]:
                catalog = self._write_fingerprints(options, app_label, catalog, catalog_path, pages)
        except (CatalogFormatError, CatalogWriteError) as exc:
            raise CommandError(str(exc), returncode=EXIT_USAGE) from exc
        check_references(catalog, set(pages))

        previous = None
        if state_path.exists():
            try:
                previous = json.loads(state_path.read_text(encoding="utf-8"))
            except ValueError as exc:
                raise CommandError(f"{state_path} is not valid JSON: {exc}", returncode=EXIT_USAGE) from exc

        decisions_path = self._decisions_file(options)
        records = parse_decisions(decisions_path.read_text(encoding="utf-8")) if decisions_path else []
        source = None
        if decisions_path:
            try:
                source = str(decisions_path.relative_to(self._repo_root()))
            except ValueError:
                source = str(decisions_path)

        result = reconcile(pages, catalog, app_label, previous, records, source)
        report = render_report(result)

        if options["check"]:
            self.stdout.write(report)
            if result.stale_snapshot:
                self.stdout.write("Note: backend-state.json is not current; regenerate it locally and commit.")
        else:
            keep = {l: e.get("reviewed_fingerprint") for l, e in catalog.entries.items()}
            state_path.write_text(dump_snapshot(build_snapshot(pages, app_label, previous, keep)), encoding="utf-8")
            report_path.write_text(report, encoding="utf-8")
            self.stdout.write(f"Wrote {state_path} and {report_path}.")
            self.stdout.write(
                f"missing={len(result.missing)} orphaned={len(result.orphaned)} "
                f"incomplete={len(result.incomplete)} open_reviews={len(result.open_reviews)}")

        if result.blocking:
            raise CommandError(
                "Page Catalog coverage incomplete "
                f"(missing={len(result.missing)}, orphaned={len(result.orphaned)}, "
                f"incomplete={len(result.incomplete)}). See review-report.md.",
                returncode=EXIT_COVERAGE)

    # ------------------------------------------------------ fingerprint writes
    def _write_fingerprints(self, options, app_label, catalog, catalog_path, pages):
        if not catalog.exists:
            raise CatalogWriteError(f"{catalog_path} does not exist; nothing to mark.")
        with open(catalog_path, encoding="utf-8", newline="") as fh:  # keep CRLF/LF as-is
            text = fh.read()

        if options["baseline"]:
            targets = [
                l for l, e in catalog.entries.items()
                if l in pages and catalog.relevant(l) and l not in catalog.problems
                and not e.get("reviewed_fingerprint")
            ]
        else:
            targets = []
            for raw in options["mark_reviewed"]:
                label = raw if "." in raw else f"{app_label}.{raw}"
                if label not in pages:
                    raise CatalogWriteError(f"{label} is not a current page type.")
                if label not in catalog.entries or not catalog.relevant(label):
                    raise CatalogWriteError(f"{label} has no administrator-relevant catalog entry.")
                if label in catalog.problems:
                    raise CatalogWriteError(f"{label} entry is incomplete/invalid; fix it before marking reviewed.")
                targets.append(label)

        for label in targets:
            text = set_reviewed_fingerprint(text, label, pages[label]["fingerprint"])
        if targets:
            with open(catalog_path, "w", encoding="utf-8", newline="") as fh:
                fh.write(text)
        self.stdout.write(f"reviewed_fingerprint set for {len(targets)} entr{'y' if len(targets) == 1 else 'ies'}"
                          + (": " + ", ".join(targets) if targets else "."))
        return parse_catalog(text)