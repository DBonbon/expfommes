# src/teki/management/commands/inspect_spec.py
"""
Read-only gap report for a Specification: what must be true (requirements), what covers
each one today, and what is still missing. Changes nothing in the database.

Examples (from the folder with docker-compose.yml):

    # all specifications, one line each
    docker-compose exec python python /home/app/web/manage.py inspect_spec

    # one specification, by code or by page id
    docker-compose exec python python /home/app/web/manage.py inspect_spec STE-S-1
    docker-compose exec python python /home/app/web/manage.py inspect_spec 812

    # with each requirement's statement and every linked item
    docker-compose exec python python /home/app/web/manage.py inspect_spec STE-S-1 --detail

The report shows the PUBLISHED state. "established" means the requirement exists in the
institution (a current Decision, a published Policy, or completed Initiatives); it does not
say whether it is actually used. That is a separate question.
"""
import re

from django.core.management.base import BaseCommand, CommandError
from wagtail.models import Locale

from main.pages.gov.initiative import InitiativePage
from main.pages.gov.numbering import build_reference, requirement_reference, unit_code_for
from main.pages.gov.specification import SpecificationPage, SpecificationRequirement

CODE_RE = re.compile(r"^(?:(?P<unit>.+)-)?S-(?P<num>\d+)$", re.IGNORECASE)

LABELS = {"established": "established", "in_progress": "in progress", "missing": "MISSING"}


def short(text, width=60):
    text = (text or "").strip().replace("\n", " ")
    return text if len(text) <= width else text[: width - 1] + "..."


def ref_of(page):
    return build_reference(page) or f"#{page.pk}"


class Command(BaseCommand):
    help = "Read-only gap report for a Specification (by page id or code such as STE-S-1)."

    def add_arguments(self, parser):
        parser.add_argument("ref", nargs="?", help="Page id (812) or code (STE-S-1). Omit to list all.")
        parser.add_argument("--list", action="store_true", help="One line per specification.")
        parser.add_argument("--detail", action="store_true", help="Show statements and every linked item.")
        parser.add_argument("--locale", help="Language code used to resolve a code (default: the site default).")

    # ------------------------------------------------------------------ entry
    def handle(self, *args, **options):
        locale = self._locale(options.get("locale"))
        ref = options.get("ref")
        if options.get("list") or not ref:
            return self._list(locale)
        spec = self._resolve(ref.strip(), locale)
        self._report(spec, detail=options.get("detail"))

    def _locale(self, code):
        if not code:
            return Locale.get_default()
        locale = Locale.objects.filter(language_code=code).first()
        if locale is None:
            raise CommandError(f"Unknown locale '{code}'.")
        return locale

    # --------------------------------------------------------------- resolving
    def _resolve(self, ref, locale):
        if ref.isdigit():
            spec = SpecificationPage.objects.filter(pk=int(ref)).first()
            if spec is None:
                raise CommandError(f"No Specification with page id {ref}.")
            return spec

        match = CODE_RE.match(ref)
        if not match:
            raise CommandError("Give a page id (e.g. 812) or a code (e.g. STE-S-1).")
        number = int(match.group("num"))
        unit = (match.group("unit") or "").upper()

        candidates = SpecificationPage.objects.filter(number=number, locale=locale)
        if unit:
            found = [p for p in candidates if (unit_code_for(p) or "").upper() == unit]
        else:
            found = list(candidates)

        if not found:
            hint = f" in locale '{locale.language_code}'" if SpecificationPage.objects.filter(number=number).exists() else ""
            raise CommandError(f"No Specification with code {ref}{hint}. Try --list, or --locale.")
        if len(found) > 1:
            codes = ", ".join(f"{ref_of(p)} (id {p.pk})" for p in found)
            raise CommandError(f"{ref} is ambiguous: {codes}. Add the body code, or use the page id.")
        return found[0]

    # -------------------------------------------------------------------- list
    def _list(self, locale):
        specs = sorted(
            SpecificationPage.objects.filter(locale=locale),
            key=lambda p: (unit_code_for(p) or "", p.number or 10**9, p.pk),
        )
        if not specs:
            self.stdout.write(f"No specifications in locale '{locale.language_code}'.")
            return
        self.stdout.write(f"Specifications ({locale.language_code}): {len(specs)}\n")
        for spec in specs:
            reqs = self._requirements(spec)
            assessed = [r.assessment for r in reqs]
            kids = list(InitiativePage.objects.child_of(spec).live())
            done = sum(1 for k in kids if k.status == "completed")
            state = spec.status if spec.live else "unpublished"
            self.stdout.write(
                f"  {ref_of(spec):<14} {state:<11} {short(spec.title, 44):<44}  "
                f"requirements {assessed.count('established')}/{len(assessed)} established"
                f" | initiatives {len(kids)} ({done} completed)"
            )

    # ------------------------------------------------------------------ report
    def _requirements(self, spec):
        return list(
            SpecificationRequirement.objects.filter(specification=spec)
            .order_by("sort_order", "id")
            .prefetch_related("decisions", "policies", "initiatives")
        )

    def _counts(self, req, kind, page):
        """Does this linked item count towards the assessment? (same rule as `assessment`)"""
        if not page.live:
            return False
        if kind == "decision":
            return page.status == "current"
        if kind == "policy":
            return page.status == "published"
        return page.status in req.COMMITTED_STATUSES

    def _report(self, spec, detail=False):
        out = self.stdout.write
        reqs = self._requirements(spec)

        # ---- header
        state = spec.status if spec.live else "unpublished draft"
        out(f"{ref_of(spec)}  {spec.title}")
        out(f"  page id {spec.pk} | {spec.locale.language_code} | {state} | priority {spec.priority}")
        if spec.live and spec.has_unpublished_changes:
            out("  Note: there are unpublished changes; this report shows the published version.")
        adopted = [ref_of(d) for d in spec.legal_refs.all()]
        out(f"  adopted by: {', '.join(adopted) if adopted else '-'}")
        out(f"  status ref: {ref_of(spec.status_ref) if spec.status_ref_id else '-'}"
            f" | supersedes: {ref_of(spec.supersedes) if spec.supersedes_id else '-'}")
        out("")

        # ---- requirements
        assessed = [r.assessment for r in reqs]
        total = len(reqs)
        out(f"Requirements: {assessed.count('established')} established | "
            f"{assessed.count('in_progress')} in progress | {assessed.count('missing')} missing  (of {total})")
        if not reqs:
            out("  None yet. Add them in the admin under Requirements on this Specification.")
        if reqs and any(r.number is None for r in reqs):
            out("  (requirements are numbered once the specification is published)")
        out("")

        for req in reqs:
            label = requirement_reference(req) or "(unnumbered)"
            assessment = req.assessment
            tags, hidden = [], 0
            for kind, items in (("decision", req.decisions.all()),
                                ("policy", req.policies.all()),
                                ("initiative", req.initiatives.all())):
                for page in items:
                    if self._counts(req, kind, page):
                        tags.append(ref_of(page) + (f" ({page.status})" if kind == "initiative" else ""))
                    else:
                        hidden += 1
            evidence = ", ".join(tags) if tags else "-"
            extra = f"  [+{hidden} linked, not counted]" if hidden else ""
            out(f"  {label:<15} {LABELS[assessment]:<12} {short(req.title, 40):<40} {evidence}{extra}")
            if detail:
                if req.statement:
                    out(f"                  statement: {short(req.statement, 100)}")
                for kind, items in (("decision", req.decisions.all()),
                                    ("policy", req.policies.all()),
                                    ("initiative", req.initiatives.all())):
                    for page in items:
                        why = "" if self._counts(req, kind, page) else \
                            f"  <- not counted ({'unpublished' if not page.live else page.status})"
                        out(f"                  {kind:<10} {ref_of(page):<14} {page.status:<10} {short(page.title, 40)}{why}")

        gaps = [r for r in reqs if r.assessment == "missing"]
        running = [r for r in reqs if r.assessment == "in_progress"]
        if gaps:
            out("")
            out("Gaps (nothing covers these yet): " + "; ".join(f"R{r.number or '-'} {short(r.title, 30)}" for r in gaps))
        if running:
            out("In progress: " + "; ".join(f"R{r.number or '-'} {short(r.title, 30)}" for r in running))

        # ---- initiatives under this specification
        out("")
        kids_all = list(InitiativePage.objects.child_of(spec))
        kids = [k for k in kids_all if k.live]
        kids.sort(key=lambda k: (k.sequence is None, k.sequence or 0, k.number or 10**9, k.pk))
        unpublished = len(kids_all) - len(kids)
        out(f"Initiatives: {len(kids)} published" + (f", {unpublished} unpublished (not shown)" if unpublished else ""))
        unlinked = []
        for k in kids:
            addresses = sorted(
                f"R{r.number}" for r in k.addressed_requirements.filter(specification=spec) if r.number
            )
            if not addresses:
                unlinked.append(k)
            deps = ", ".join(ref_of(d) for d in k.dependencies.all()) or "-"
            seq = f"#{k.sequence}" if k.sequence is not None else "  "
            out(f"  {ref_of(k):<14} {seq:<4} {k.status:<10} {short(k.title, 40):<40} "
                f"addresses: {', '.join(addresses) or '-'} | depends on: {deps}")
        if unlinked:
            out("")
            out("Initiatives that address no requirement: " + ", ".join(ref_of(k) for k in unlinked))
