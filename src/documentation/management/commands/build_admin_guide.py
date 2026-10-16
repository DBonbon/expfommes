# src/documentation/management/commands/build_admin_guide.py
import subprocess
import sys
from pathlib import Path

from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError

from documentation import navigation
from documentation.screens import spec as screens

EXIT_FAILED = 1
APP_ROOT = Path(navigation.__file__).resolve().parent


def _wagtail_basics(check, stdout):
    """Consistency of the Wagtail-basics units (offline; the upstream comparison is wagtail/check.py)."""
    script = APP_ROOT / "wagtail" / "check_adapted.py"
    result = subprocess.run([sys.executable, str(script)], cwd=APP_ROOT.parent,
                            capture_output=True, text=True)
    stdout.write(result.stdout.rstrip())
    if result.returncode != 0:
        raise CommandError(result.stderr.strip() or "Wagtail-basics check failed.", returncode=EXIT_FAILED)


def _navigation(check, stdout):
    errors = navigation.validate(navigation.load())
    if errors:
        raise CommandError("Navigation problems:\n  " + "\n  ".join(errors), returncode=EXIT_FAILED)
    sections = navigation.resolve(navigation.load())
    count = sum(len(g["entries"]) for s in sections for g in s["groups"])
    stdout.write(f"Navigation OK: {len(sections)} sections, {count} entries.")


def _screenshots(check, stdout):
    """shots.yaml valid; every shot a guide uses exists and has its picture; no unused or stray shots."""
    try:
        spec = screens.load()
    except screens.ShotSpecError as exc:
        raise CommandError(str(exc), returncode=EXIT_FAILED) from exc
    errors, notes = screens.check(spec)
    for note in notes:
        stdout.write(f"  note: {note}")
    if errors:
        raise CommandError("Screenshot problems:\n  " + "\n  ".join(errors), returncode=EXIT_FAILED)
    used = len(screens.find_references())
    stdout.write(f"Screenshots OK: {len(spec['shots'])} shot(s), {used} used by the guide.")


def _command(name):
    def run(check, stdout):
        call_command(name, *(["--check"] if check else []), stdout=stdout)
    return run


STEPS = [
    ("Page Catalog", _command("check_page_catalog")),
    ("Page Guide facts", _command("page_guide_state")),
    ("Page Guides", _command("render_page_guides")),
    ("Block Guide facts", _command("block_guide_state")),
    ("Wagtail basics", _wagtail_basics),
    ("Navigation", _navigation),
    ("Screenshots", _screenshots),
]


class Command(BaseCommand):
    """
    Build and check the whole Administrator Guide, in order:
    Page Catalog -> Page Guide facts -> Page Guides -> Block Guide facts -> Wagtail basics -> navigation
    -> screenshots.

        manage.py build_admin_guide           # regenerate everything, then check
        manage.py build_admin_guide --check   # read-only: is everything current? (CI)

    Stops at the first failing step. Exit codes: 0 ok, 1 a step failed.
    The Wagtail upstream comparison (network) stays separate: python3 documentation/wagtail/check.py
    Taking screenshots stays separate too (browser, local site): documentation/screens/capture.py
    """

    help = "Build and check the Administrator Guide."

    def add_arguments(self, parser):
        parser.add_argument("--check", action="store_true", help="Read-only: report anything out of date.")

    def handle(self, *args, **options):
        check = options["check"]
        for n, (title, step) in enumerate(STEPS, 1):
            self.stdout.write(f"\n== {n}/{len(STEPS)} {title} ==")
            try:
                step(check, self.stdout)
            except CommandError as exc:
                raise CommandError(f"Step {n} ({title}) failed: {exc}", returncode=EXIT_FAILED) from exc
        self.stdout.write("\nAdministrator Guide: " + ("all checks passed." if check else "built and checked."))
