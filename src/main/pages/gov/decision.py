# src/main/pages/gov/decision.py
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from wagtail.admin.forms import WagtailAdminPageForm
from wagtail.admin.panels import FieldPanel
from wagtail.fields import RichTextField
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtailautocomplete.edit_handlers import AutocompletePanel

from main.pages.base import PageKind
from main.pages.base import BasePage
from main.pages.gov.numbering import NumberedPageMixin


DECISION_TYPES = [
    ("general", _("General")),
    ("procedure", _("Procedure")),
    ("architecture", _("Architecture")),
    ("guideline", _("Guideline")),
    ("strategy", _("Strategy")),
    ("practice", _("Practice")),
    ("determination", _("Determination")),
]

# Automated — set in save(), not directly editable in the admin.
STATUS_CHOICES = [
    ("draft", _("Draft")),
    ("current", _("Current")),
    ("superseded", _("Superseded")),
    ("revoked", _("Revoked")),
]


class DecisionPageForm(WagtailAdminPageForm):
    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("decision_type") in ("guideline", "procedure") and not cleaned_data.get("explains_policy"):
            self.add_error(
                "explains_policy",
                _("Required for Guideline and Procedure records.")
            )
        return cleaned_data


class DecisionPage(NumberedPageMixin, HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.CONTENT
    number_kind = "decision"
    number_scope = "body"
    parent_page_types = ["main.DomainPage"]
    subpage_types = []
    base_form_class = DecisionPageForm

    # --- Identity ---
    decision_type = models.CharField(max_length=30, choices=DECISION_TYPES, default="general")
    decision_date = models.DateField(
        null=True, blank=True,
        help_text=_("Automatically set to the date this record is first published."),
    )
    summary = models.CharField(
        max_length=300,
        help_text=_("Shown in listings/search to everyone permitted to read the record."),
    )
    public_notice = models.CharField(
        max_length=300,
        blank=True,
        help_text=_("Shown publicly only when the decision is restricted but its existence may be disclosed."),
    )

    # --- Content ---
    decision_text = RichTextField()

    # --- Attachments ---
    source_url = models.URLField(blank=True)
    attachments = models.ManyToManyField("customdocument.CustomDocument", blank=True, related_name="+")

    # --- Explains (Guideline / Procedure only) ---
    explains_policy = models.ForeignKey(
        "main.PolicyPage", null=True, blank=True, on_delete=models.PROTECT, related_name="explained_by",
        help_text=_(
            "The Policy this record explains or applies. Required for Guideline and Procedure "
            "records; not used for the other types."
        ),
    )

    # --- Institutional status ---
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default="draft",
        help_text=_("Automatically derived — Draft while unpublished, Current once live, Superseded "
                    "or Revoked when the corresponding field below is set. Not directly editable."),
    )
    effective_date = models.DateField(blank=True, null=True)
    expiry_date = models.DateField(blank=True, null=True)
    superseded_by = models.ForeignKey(
        "self", blank=True, null=True, on_delete=models.SET_NULL, related_name="supersedes",
        help_text=_("If this record has been replaced, the record that replaces it. Setting this "
                    "automatically marks this record's status as Superseded on save."),
    )
    revoked_by = models.ForeignKey(
        "self", blank=True, null=True, on_delete=models.SET_NULL, related_name="revokes",
        help_text=_("If this record has been revoked, the record that revoked it. Setting this "
                    "automatically marks this record's status as Revoked on save."),
    )
    status_note = models.TextField(blank=True)

    content_panels = BasePage.content_panels + [
        FieldPanel("decision_type"),
        FieldPanel("summary"),
        FieldPanel("public_notice"),

        FieldPanel("decision_text"),

        FieldPanel("source_url"),
        FieldPanel("attachments"),

        AutocompletePanel("explains_policy", target_model="main.PolicyPage"),

        FieldPanel("effective_date"),
        FieldPanel("expiry_date"),
        AutocompletePanel("superseded_by", target_model="main.DecisionPage"),
        AutocompletePanel("revoked_by", target_model="main.DecisionPage"),
        FieldPanel("status_note"),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.gov.decision_serializer.DecisionPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Decision")

    @property
    def issuing_body(self):
        """Derived from tree position — the nearest GovUnitPage ancestor.
        Not a stored field; mirrors the pattern used for Domain reference numbers."""
        from main.pages.gov.gov_unit import GovUnitPage
        ancestor = self.get_ancestors().type(GovUnitPage).specific().last()
        return ancestor

    def clean(self):
        super().clean()
        if not self.effective_date and self.decision_date:
            self.effective_date = self.decision_date

    def save(self, *args, **kwargs):
        if not self.decision_date and self.live:
            self.decision_date = timezone.now().date()

        if self.revoked_by_id:
            self.status = "revoked"
        elif self.superseded_by_id:
            self.status = "superseded"
        elif self.live:
            self.status = "current"
        else:
            self.status = "draft"

        super().save(*args, **kwargs)