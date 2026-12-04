# main/pages/gov/specification.py
from django.core.exceptions import ObjectDoesNotExist
from django.db import models, transaction
from django.utils.translation import gettext_lazy as _
from modelcluster.fields import ParentalKey, ParentalManyToManyField
from modelcluster.models import ClusterableModel
from wagtail.admin.panels import FieldPanel, InlinePanel
from wagtail.fields import RichTextField
from wagtail.models import Orderable, PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtailautocomplete.edit_handlers import AutocompletePanel

from main.pages.base import BasePage
from main.pages.base import PageKind
from main.pages.gov.numbering import NumberedPageMixin, next_number, reserve_number


STATUS_CHOICES = [
    ("draft", _("Draft")),
    ("proposed", _("Proposed")),
    ("adopted", _("Adopted")),
    ("on_hold", _("On hold")),
    ("superseded", _("Superseded")),
    ("completed", _("Completed")),
]

PRIORITY_CHOICES = [
    ("critical", _("Critical")),
    ("high", _("High")),
    ("normal", _("Normal")),
    ("later", _("Later")),
]


# specification.py
class SpecificationPage(NumberedPageMixin, HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.CONTENT
    number_kind = "specification"
    number_scope = "body"
    parent_page_types = ["main.SpecificationIndexPage"]
    subpage_types = ["main.InitiativePage"]

    summary = models.CharField(max_length=300)
    body = RichTextField(blank=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default="normal")

    legal_refs = models.ManyToManyField(
        "main.DecisionPage", blank=True, related_name="adopted_specifications",
        help_text=_("Decision(s) that adopted this specification."),
    )
    status_ref = models.ForeignKey(
        "main.DecisionPage", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
        help_text=_("Decision responsible for the current on_hold/superseded/etc. status, if any."),
    )
    supersedes = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.SET_NULL, related_name="superseded_by_spec",
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("summary"),
        FieldPanel("body"),
        FieldPanel("status"),
        FieldPanel("priority"),
        AutocompletePanel("legal_refs", target_model="main.DecisionPage"),
        AutocompletePanel("status_ref", target_model="main.DecisionPage"),
        AutocompletePanel("supersedes", target_model="main.SpecificationPage"),
        InlinePanel("requirements", label=_("Requirements")),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.gov.specification_serializer.SpecificationPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Specification")


class SpecificationRequirement(Orderable, ClusterableModel):
    """One success condition of a Specification: something that must be true for the goal
    to count as achieved. Whether it is met is DERIVED from what it links to (see
    `assessment`), never entered by hand.

    `number` is permanent, counted per specification (shared by all its translations) and
    never reused, even after a requirement is deleted. Same rule as page numbers: it is
    assigned only while the specification is published, so a never-published draft has no
    requirement numbers and deleting draft rows burns nothing."""

    # Initiative states that count as real work. A draft or merely proposed idea does not.
    COMMITTED_STATUSES = ("adopted", "active", "on_hold", "completed")

    specification = ParentalKey(
        "main.SpecificationPage", on_delete=models.CASCADE, related_name="requirements",
    )
    number = models.PositiveIntegerField(
        null=True, blank=True, editable=False,
        help_text=_("Permanent number within the specification. Assigned automatically; never changes."),
    )
    title = models.CharField(max_length=200)
    statement = models.TextField(
        blank=True,
        help_text=_("What must be true for this requirement to count as met."),
    )
    decisions = ParentalManyToManyField(
        "main.DecisionPage", blank=True, related_name="as_evidence_for",
        help_text=_("Decision(s) showing this is already in place."),
    )
    policies = ParentalManyToManyField(
        "main.PolicyPage", blank=True, related_name="as_evidence_for",
        help_text=_("Policy(ies) showing this is already in place."),
    )
    initiatives = ParentalManyToManyField(
        "main.InitiativePage", blank=True, related_name="addressed_requirements",
        help_text=_("Initiative(s) doing the work to meet this."),
    )

    panels = [
        FieldPanel("number", read_only=True),
        FieldPanel("title"),
        FieldPanel("statement"),
        AutocompletePanel("decisions", target_model="main.DecisionPage"),
        AutocompletePanel("policies", target_model="main.PolicyPage"),
        AutocompletePanel("initiatives", target_model="main.InitiativePage"),
    ]

    class Meta(Orderable.Meta):
        verbose_name = _("Requirement")

    def __str__(self):
        return f"{self.number or '?'}. {self.title}"

    @property
    def assessment(self):
        """Derived, never stored. Says whether the requirement is ESTABLISHED, not whether
        it is operating well; operation is a separate question.

        established  a live current Decision or published Policy is linked, or every
                     committed linked Initiative is completed
        in_progress  at least one committed linked Initiative is not completed
        missing      nothing that counts is linked
        """
        if any(d.live and d.status == "current" for d in self.decisions.all()):
            return "established"
        if any(p.live and p.status == "published" for p in self.policies.all()):
            return "established"
        committed = [
            i for i in self.initiatives.all()
            if i.live and i.status in self.COMMITTED_STATUSES
        ]
        if committed:
            return "established" if all(i.status == "completed" for i in committed) else "in_progress"
        return "missing"

    def _scope(self):
        # One counter per specification family (all locales), so numbers are never
        # issued twice across translations.
        try:
            return self.specification.translation_key
        except ObjectDoesNotExist:
            return self.specification_id or 0

    def _specification_is_live(self):
        try:
            return bool(self.specification.live)
        except ObjectDoesNotExist:
            return False

    def save(self, *args, **kwargs):
        # The database is authoritative. A revision saved before this row had a number
        # must not wipe or re-issue the stored one.
        if self.pk:
            stored = type(self).objects.filter(pk=self.pk).values_list("number", flat=True).first()
            if stored is not None:
                self.number = stored
        with transaction.atomic():
            if self.number is None:
                if self._specification_is_live():
                    self.number = next_number("requirement", self._scope())
            elif self._state.adding:
                # Arrived with a number already set (a copied page or a translation):
                # keep it, and make sure the counter never hands it out again.
                reserve_number("requirement", self._scope(), self.number)
            super().save(*args, **kwargs)
