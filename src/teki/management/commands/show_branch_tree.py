# teki/management/commands/show_branch_tree.py
#
# Destination in your repo: src/teki/management/commands/show_branch_tree.py
# (create empty __init__.py in management/ and management/commands/ if
# they don't already exist for this app).
#
# Usage (inside the python container):
#   docker-compose exec python manage.py show_branch_tree --slug governance
#   docker-compose exec python manage.py show_branch_tree --slug governance --depth 2
#   docker-compose exec python manage.py show_branch_tree --title Governance
#
# Finds the page with the given slug (or title, case-insensitive) that is a
# DIRECT CHILD of the site's HomePage, in the English locale, then walks and
# prints its descendants (also English locale) as an indented id + title tree.
#
# --depth N limits how many levels below the branch root are printed
# (root itself is depth 0). Omit --depth to print the whole branch.

from django.core.management.base import BaseCommand, CommandError
from wagtail.models import Locale, Page


class Command(BaseCommand):
    help = "Print an id + title tree for one branch directly under HomePage (English locale)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--slug", type=str, default=None,
            help="Slug of the branch root (direct child of HomePage).",
        )
        parser.add_argument(
            "--title", type=str, default=None,
            help="Title of the branch root, case-insensitive (alternative to --slug).",
        )
        parser.add_argument(
            "--depth", type=int, default=None,
            help="How many levels below the branch root to print. Omit for the full branch.",
        )
        parser.add_argument(
            "--locale", type=str, default="en",
            help="Language code to filter on (default: en).",
        )

    def handle(self, *args, **options):
        if not options["slug"] and not options["title"]:
            raise CommandError("Pass --slug or --title to identify the branch root.")

        try:
            locale = Locale.objects.get(language_code=options["locale"])
        except Locale.DoesNotExist:
            raise CommandError(f"No Locale with language_code={options['locale']!r}.")

        home = Page.objects.filter(depth=2, locale=locale).specific().first()
        if not home:
            raise CommandError(f"No root-level page found for locale={options['locale']!r}.")

        candidates = home.get_children().filter(locale=locale)
        if options["slug"]:
            candidates = candidates.filter(slug=options["slug"])
        else:
            candidates = candidates.filter(title__iexact=options["title"])

        root = candidates.specific().first()
        if not root:
            self.stdout.write(self.style.ERROR(
                f"No direct child of {home.title!r} (id={home.id}) matches that slug/title. "
                f"Direct children of {home.title!r} are:"
            ))
            for child in home.get_children().filter(locale=locale).specific():
                self.stdout.write(f"  id={child.id}  slug={child.slug}  title={child.title}")
            return

        self.stdout.write(self.style.SUCCESS(
            f"\n{root.title}  (id={root.id}, type={root.specific_class.__name__}, "
            f"slug={root.slug}, locale={options['locale']})\n"
        ))

        descendants = root.get_descendants().filter(locale=locale).specific()
        for page in descendants:
            rel_depth = page.depth - root.depth
            if options["depth"] is not None and rel_depth > options["depth"]:
                continue
            indent = "  " * rel_depth
            live_flag = "" if page.live else "  [DRAFT]"
            self.stdout.write(
                f"{indent}id={page.id}  {page.title}  ({page.specific_class.__name__}){live_flag}"
            )