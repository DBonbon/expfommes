# src/teki/management/commands/convert_governance_landing.py
"""
One-off structural conversion: move the Fommes registry (PolicyIndexPage,
GovUnitIndexPage) off the old "Governance" SectionContentPage and onto a new,
dedicated GovLandingPage in the same tree position - same parent, same slug,
same URL once the swap completes.

Why this exists: PolicyIndexPage and GovUnitIndexPage now only accept
GovLandingPage as a parent (see main/pages/gov/policy_index.py and
gov_unit_index.py). The single Fommes registry still lives under the old
SectionContentPage from before that change, so it needs to be moved once,
by hand, rather than by a schema migration - moving live content across
page types isn't something Django's migration framework does for you.

USAGE - always dry-run first:

    manage.py convert_governance_landing

This only reads the database and prints a report: which "Governance" landing
page it found, where PolicyIndexPage/GovUnitIndexPage currently live, and
whether anything would block the move. Nothing is changed.

Once the report looks right, re-run with the exact page ID it printed:

    manage.py convert_governance_landing --commit --page-id=123

Requiring the ID again on the commit run is deliberate: it has to match what
the dry run just found, so a stale command line or a typo can't apply this
to the wrong page. The whole conversion runs in one transaction - if
anything fails partway, nothing is left half-done.

What is NOT handled here (both deliberate, per the current plan):
  - Translations / wagtail_localize aliases for this page in other locales -
    postponed, as agreed, to be revisited separately.
  - The `topics` field on the old SectionContentPage - GovLandingPage has no
    such field (a governance root isn't tagged content the way a landing
    page is). If the old page has topics set, this command warns and drops
    them; it does not invent a place to put them.
"""
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from main.pages.section.section_content import SectionContentPage
from main.pages.gov.gov_landing import GovLandingPage
from main.pages.gov.policy_index import PolicyIndexPage
from main.pages.gov.gov_unit_index import GovUnitIndexPage
from main.pages.home import HomePage


class Command(BaseCommand):
    help = "Move the Fommes governance registry from its old SectionContentPage onto a new GovLandingPage."

    def add_arguments(self, parser):
        parser.add_argument("--title", default="Governance",
                             help="Title of the SectionContentPage to convert (default: 'Governance').")
        parser.add_argument("--commit", action="store_true",
                             help="Actually perform the move. Without this, only a report is printed.")
        parser.add_argument("--page-id", type=int, default=None,
                             help="Required with --commit: must match the ID the dry run reported, "
                                  "as a safety check against running this against the wrong page.")
        parser.add_argument("--tmp-slug", default="governance-new-tmp",
                             help="Temporary slug for the new page while both pages briefly coexist.")
        parser.add_argument("--tmp-title", default=None,
                             help="Temporary title for the new page while both pages briefly coexist "
                                  "(BasePage.clean() rejects two siblings with the same title, case-"
                                  "insensitive, in the same locale - see main/pages/base.py). Defaults "
                                  "to '<title> (converting)'.")
        parser.add_argument("--locale", default=None,
                             help="Language code of the page to convert (e.g. 'en'). Defaults to the "
                                  "site's default locale. Required to disambiguate when the same title "
                                  "exists in more than one locale, as with translated 'Governance' pages.")

    def handle(self, *args, **options):
        title = options["title"]
        commit = options["commit"]
        given_id = options["page_id"]
        tmp_slug = options["tmp_slug"]
        tmp_title = options["tmp_title"] or f"{title} (converting)"
        locale_code = options["locale"]

        old_page = self._find_old_page(title, locale_code)
        policy_idx = PolicyIndexPage.objects.filter(locale=old_page.locale).first()
        gov_unit_idx = GovUnitIndexPage.objects.filter(locale=old_page.locale).first()

        other_locale_policy = PolicyIndexPage.objects.exclude(locale=old_page.locale)
        other_locale_gov_unit = GovUnitIndexPage.objects.exclude(locale=old_page.locale)
        if other_locale_policy.exists() or other_locale_gov_unit.exists():
            self.stdout.write(self.style.WARNING(
                "Note: found PolicyIndexPage/GovUnitIndexPage in other locales "
                f"({[(p.id, str(p.locale)) for p in other_locale_policy]} / "
                f"{[(p.id, str(p.locale)) for p in other_locale_gov_unit]}). "
                "These are left untouched - translations are out of scope for this command."
            ))

        self._print_report(old_page, policy_idx, gov_unit_idx)

        if not commit:
            self.stdout.write("")
            self.stdout.write(self.style.WARNING(
                f"Dry run only - nothing changed. To perform the move, re-run with:\n"
                f"    manage.py convert_governance_landing --commit --page-id={old_page.id}"
            ))
            return

        if given_id != old_page.id:
            raise CommandError(
                f"--page-id={given_id} does not match the page this command found (id={old_page.id}). "
                f"Re-run the dry run (no flags) and pass the ID it reports."
            )

        with transaction.atomic():
            new_page = self._create_new_page(old_page, tmp_slug, tmp_title)
            self._move_children(old_page, new_page, policy_idx, gov_unit_idx)
            self._retire_old_page(old_page)
            self._claim_original_slug_and_title(new_page, old_page)

        self.stdout.write(self.style.SUCCESS(
            f"Done. GovLandingPage id={new_page.id} now lives where '{title}' used to, "
            f"slug='{new_page.slug}', url={new_page.get_url() or '(not routable yet - check a Site root)'}"
        ))

    # -----------------------------------------------------------------
    # steps
    # -----------------------------------------------------------------

    def _find_old_page(self, title, locale_code):
        from wagtail.models import Locale

        locale = Locale.objects.get(language_code=locale_code) if locale_code else Locale.get_default()

        candidates = SectionContentPage.objects.filter(title__iexact=title, locale=locale)
        under_home = [p for p in candidates if isinstance(p.get_parent().specific, HomePage)]

        if not under_home:
            all_locales = SectionContentPage.objects.filter(title__iexact=title).values_list(
                "id", "locale__language_code")
            hint = f" (found under other locales: {list(all_locales)})" if all_locales else ""
            raise CommandError(
                f"No SectionContentPage titled '{title}' found directly under a HomePage in "
                f"locale '{locale.language_code}'.{hint} Pass --locale=<code> and/or "
                f"--title=<exact title> to target the right page."
            )
        if len(under_home) > 1:
            ids = ", ".join(str(p.id) for p in under_home)
            raise CommandError(
                f"Found more than one SectionContentPage titled '{title}' under a HomePage in "
                f"locale '{locale.language_code}' (ids: {ids}). Narrow it down with --title - this "
                f"command only acts on a single, unambiguous page."
            )
        return under_home[0]

    def _print_report(self, old_page, policy_idx, gov_unit_idx):
        self.stdout.write(f"Old page:      id={old_page.id}  title='{old_page.title}'  "
                           f"slug='{old_page.slug}'  locale={old_page.locale}  live={old_page.live}")
        self.stdout.write(f"  intro length:  {len(old_page.intro or '')} chars")
        self.stdout.write(f"  body blocks:   {len(old_page.body)}")
        self.stdout.write(f"  draft length:  {len(old_page.draft or '')} chars"
                           + ("  (carried over)" if old_page.draft else ""))
        topic_count = old_page.topics.count()
        if topic_count:
            self.stdout.write(self.style.WARNING(
                f"  topics set:    {topic_count} - GovLandingPage has no topics field; "
                f"these will NOT be carried over."
            ))
        else:
            self.stdout.write("  topics set:    0")

        direct_children = list(old_page.get_children().all())
        self.stdout.write(f"  direct children of old page: {len(direct_children)}")
        for c in direct_children:
            self.stdout.write(f"    - id={c.id} '{c.title}' ({c.specific_class.__name__ if c.specific_class else '?'})")

        if policy_idx:
            self.stdout.write(f"PolicyIndexPage:   id={policy_idx.id}  parent id={policy_idx.get_parent().id} "
                               f"({'under old page' if policy_idx.get_parent().id == old_page.id else 'ELSEWHERE'})")
        else:
            self.stdout.write("PolicyIndexPage:   none exist yet - nothing to move")

        if gov_unit_idx:
            self.stdout.write(f"GovUnitIndexPage:  id={gov_unit_idx.id}  parent id={gov_unit_idx.get_parent().id} "
                               f"({'under old page' if gov_unit_idx.get_parent().id == old_page.id else 'ELSEWHERE'})")
        else:
            self.stdout.write("GovUnitIndexPage:  none exist yet - nothing to move")

        others = [c for c in direct_children
                  if (not policy_idx or c.id != policy_idx.id) and (not gov_unit_idx or c.id != gov_unit_idx.id)]
        if others:
            self.stdout.write(self.style.ERROR(
                f"  {len(others)} other child page(s) also live directly under the old page (listed above). "
                f"The commit run will abort rather than delete a page that still has content on it - "
                f"move or remove these first if you want the old page retired."
            ))

    def _create_new_page(self, old_page, tmp_slug, tmp_title):
        home = old_page.get_parent().specific
        new_page = GovLandingPage(
            title=tmp_title,
            slug=tmp_slug,
            locale=old_page.locale,
            intro=old_page.intro,
            body=old_page.body.raw_data,
            draft=old_page.draft,
            seo_title=old_page.seo_title,
            search_description=old_page.search_description,
            show_in_menus=old_page.show_in_menus,
        )
        home.add_child(instance=new_page)
        new_page.live = False
        new_page.save()
        revision = new_page.save_revision()
        if old_page.live:
            revision.publish()
            new_page.refresh_from_db()  # publish() updates the DB row, not this in-memory object
        self.stdout.write(f"Created GovLandingPage id={new_page.id} under Home, temp slug='{tmp_slug}' "
                           f"(live={new_page.live})")
        return new_page

    def _move_children(self, old_page, new_page, policy_idx, gov_unit_idx):
        for idx, label in ((policy_idx, "PolicyIndexPage"), (gov_unit_idx, "GovUnitIndexPage")):
            if idx is None:
                continue
            idx.move(new_page, pos="last-child")
            self.stdout.write(f"Moved {label} id={idx.id} under new GovLandingPage id={new_page.id}")

        remaining = list(old_page.get_children().all())
        if remaining:
            names = ", ".join(f"id={c.id} '{c.title}'" for c in remaining)
            raise CommandError(
                f"Old page still has {len(remaining)} child page(s) after moving the registry out "
                f"({names}). Refusing to retire a page that still has content - move or remove "
                f"these first, then re-run. Rolling back everything from this run."
            )

    def _retire_old_page(self, old_page):
        old_id = old_page.id
        old_page.delete()
        self.stdout.write(f"Deleted old SectionContentPage id={old_id}")

    def _claim_original_slug_and_title(self, new_page, old_page_snapshot):
        # Safe only because _retire_old_page has already deleted the old page by this point -
        # BasePage.clean() would otherwise reject this title as a duplicate sibling (see
        # main/pages/base.py: title__iexact + locale match among the parent's other children).
        new_page.slug = old_page_snapshot.slug
        new_page.title = old_page_snapshot.title
        new_page.save()
        revision = new_page.save_revision()
        if new_page.live:
            revision.publish()
            new_page.refresh_from_db()
        self.stdout.write(f"Renamed new GovLandingPage to slug='{new_page.slug}' title='{new_page.title}' "
                           f"(the original URL and title)")
