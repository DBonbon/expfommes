# src/main/pages/gov/numbering.py
"""
Stored, permanent numbering for governance pages.

Rules
-----
* A page gets its `number` ONCE, the first time it is published. It never changes
  and is never reused (a deleted page leaves a gap; that is intended).
* The number is per parent: the Nth published Policy under a Domain is N; the Nth
  Domain under a parent is N. Domains flagged `is_constitutional_level` (folders)
  take no number and are skipped in citation chains.
* The full citation is built from stored numbers: BODY-TYPE-CHAIN, e.g. MANAS-P-1.2.4.
  Pages with no GovUnit ancestor (e.g. Constitution) have no BODY- prefix.
* `display_order` no longer affects numbers.
"""
from django.db import models, transaction

# Type token used in the citation. Extend here when Decision/Mandate/... join.
TYPE_TOKENS = {
    "policy": "P",
    "domain": "DOM",
}


class ReferenceCounter(models.Model):
    """Last number handed out for one scope (e.g. 'policy:123' = policies under page 123).
    A counter row (not max()+1) so a number is never reused after a deletion."""

    scope = models.CharField(max_length=100, unique=True)
    last_value = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.scope} -> {self.last_value}"


def next_number(kind, parent_pk):
    """Atomically hand out the next never-used number for `kind` under `parent_pk`."""
    with transaction.atomic():
        counter, _created = ReferenceCounter.objects.select_for_update().get_or_create(
            scope=f"{kind}:{parent_pk}", defaults={"last_value": 0}
        )
        counter.last_value += 1
        counter.save(update_fields=["last_value"])
        return counter.last_value


class NumberedPageMixin(models.Model):
    """Abstract. Adds the stored `number` and allocates it at first publish.
    Subclasses set `number_kind` (a key of TYPE_TOKENS)."""

    number_kind = ""

    number = models.PositiveIntegerField(
        null=True, blank=True, editable=False,
        help_text="Permanent number among its siblings. Assigned automatically at first publish; never changes.",
    )

    # A copied page must not inherit the original's number.
    exclude_fields_in_copy = ["number"]

    class Meta:
        abstract = True

    def _takes_number(self):
        # Organizational folders (constitutional-level Domains) are not numbered.
        return not getattr(self, "is_constitutional_level", False)

    def _allocate_number(self):
        # A translation/alias of an already-numbered page shares that page's number.
        family = (
            type(self).objects.filter(translation_key=self.translation_key, number__isnull=False)
            .exclude(pk=self.pk)
            .values_list("number", flat=True)
            .first()
        )
        if family is not None:
            return family
        parent = self.get_parent()
        return next_number(self.number_kind, parent.pk if parent else 0)

    def save(self, *args, **kwargs):
        # The database is authoritative. A revision saved before numbering existed
        # (or before this page was first published) carries no number; publishing it
        # must not wipe or re-issue the stored one.
        if self.pk:
            stored = type(self).objects.filter(pk=self.pk).values_list("number", flat=True).first()
            if stored is not None:
                self.number = stored

        if self.number is None and self.live and self.number_kind and self._takes_number():
            update_fields = kwargs.get("update_fields")
            if update_fields is not None:
                kwargs["update_fields"] = set(update_fields) | {"number"}
            with transaction.atomic():
                self.number = self._allocate_number()
                return super().save(*args, **kwargs)
        return super().save(*args, **kwargs)


def unit_code_for(page):
    """`code` of the nearest GovUnitPage ancestor, or None (e.g. Constitution/Principles)."""
    from main.pages.gov.gov_unit import GovUnitPage

    unit = GovUnitPage.objects.ancestor_of(page).order_by("-depth").first()
    return unit.code if unit else None


def reference_from_parts(kind, own_number, ancestor_domains, unit_code):
    """Format BODY-TYPE-CHAIN from stored numbers. `ancestor_domains` must be ordered
    top-down. Returns None if anything needed has no number yet."""
    if own_number is None:
        return None
    numbers = []
    for domain in ancestor_domains:
        if domain.is_constitutional_level:
            continue
        if domain.number is None:
            return None
        numbers.append(domain.number)
    numbers.append(own_number)
    chain = ".".join(str(n) for n in numbers)
    token = TYPE_TOKENS[kind]
    return f"{unit_code}-{token}-{chain}" if unit_code else f"{token}-{chain}"


def build_reference(page):
    """Citation for a single numbered page (Policy or Domain)."""
    from main.pages.gov.domain import DomainPage

    if getattr(page, "is_constitutional_level", False):
        return None
    ancestors = list(DomainPage.objects.ancestor_of(page).order_by("depth"))
    return reference_from_parts(page.number_kind, page.number, ancestors, unit_code_for(page))
