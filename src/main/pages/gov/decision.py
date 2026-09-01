from django.core.exceptions import ValidationError
from django.db import models
from django.utils.translation import gettext_lazy as _
from wagtail.admin.panels import FieldPanel
from wagtail.fields import RichTextField
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtailautocomplete.edit_handlers import AutocompletePanel

from main.pages.base import BasePage


DECISION_TYPES = [
    ("general", _("General")),
    ("appointment", _("Appointment")),
    ("mandate_or_delegation", _("Mandate or delegation")),
]

DECISION_METHODS = [
    ("authorized_role", _("Authorized role")),
    ("consensus", _("Consensus")),
    ("vote", _("Vote")),
    ("other", _("Other")),
]

STATUS_CHOICES = [
    ("current", _("Current")),
    ("superseded", _("Superseded")),
    ("revoked", _("Revoked")),
]

IMPLEMENTATION_STATUS_CHOICES = [
    ("pending", _("Pending")),
    ("in_progress", _("In progress")),
    ("completed", _("Completed")),
]


class DecisionPage(HeadlessPreviewMixin, BasePage):
    parent_page_types = ["main.DomainPage"]
    subpage_types = []
    # --- Identity ---
    decision_type = models.CharField(max_length=30, choices=DECISION_TYPES, default="general")
    issuing_body = models.ForeignKey(
        "main.GovUnitPage",
        on_delete=models.PROTECT,
        related_name="decisions",
        help_text=_("Determines the reference number prefix."),
    )
    decision_date = models.DateField()
    summary = models.CharField(
        max_length=300,
        help_text=_("Shown in listings/search to everyone permitted to read the record."),
    )
    public_notice = models.CharField(
        max_length=300,
        blank=True,
        help_text=_("Shown publicly only when the decision is restricted but its existence may be disclosed."),
    )

    # --- Decision content ---
    decision_text = RichTextField()
    reasons = RichTextField()
    alternatives_considered = RichTextField(blank=True)
    objections_or_conflicts = RichTextField(blank=True)

    # --- Decision process ---
    decision_method = models.CharField(max_length=20, choices=DECISION_METHODS)
    process_note = models.TextField(blank=True)
    source_url = models.URLField(blank=True)
    attachments = models.ManyToManyField("customdocument.CustomDocument", blank=True, related_name="+")

    # --- Authority and rule relationships ---
    authority_refs = models.ManyToManyField(
        "main.RulePage", blank=True, related_name="authorized_decisions",
        help_text=_("Rule(s) that authorize this decision."),
    )
    # affected_rules is accessed via the reverse relation from DecisionRuleRelationship.decision

    # --- Institutional status ---
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="current")
    effective_date = models.DateField(blank=True, null=True)
    expiry_date = models.DateField(blank=True, null=True)
    superseded_by = models.ForeignKey(
        "self", blank=True, null=True, on_delete=models.SET_NULL, related_name="supersedes",
    )
    revoked_by = models.ForeignKey(
        "self", blank=True, null=True, on_delete=models.SET_NULL, related_name="revokes",
    )
    status_note = models.TextField(blank=True)

    # --- Implementation ---
    implementation_status = models.CharField(
        max_length=20, choices=IMPLEMENTATION_STATUS_CHOICES, default="completed",
    )
    implementation_note = models.TextField(blank=True)
    implementation_due_date = models.DateField(blank=True, null=True)
    implementation_completed_date = models.DateField(blank=True, null=True)

    content_panels = BasePage.content_panels + [
        FieldPanel("decision_type"),
        AutocompletePanel("issuing_body", target_model="main.GovUnitPage"),
        FieldPanel("decision_date"),
        FieldPanel("summary"),
        FieldPanel("public_notice"),

        FieldPanel("decision_text"),
        FieldPanel("reasons"),
        FieldPanel("alternatives_considered"),
        FieldPanel("objections_or_conflicts"),

        FieldPanel("decision_method"),
        FieldPanel("process_note"),
        FieldPanel("source_url"),
        FieldPanel("attachments"),

        AutocompletePanel("authority_refs", target_model="main.RulePage"),

        FieldPanel("status"),
        FieldPanel("effective_date"),
        FieldPanel("expiry_date"),
        AutocompletePanel("superseded_by", target_model="main.DecisionPage"),
        AutocompletePanel("revoked_by", target_model="main.DecisionPage"),
        FieldPanel("status_note"),

        FieldPanel("implementation_status"),
        FieldPanel("implementation_note"),
        FieldPanel("implementation_due_date"),
        FieldPanel("implementation_completed_date"),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.gov.decision_serializer.DecisionPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Decision")

    def clean(self):
        super().clean()

        if not self.effective_date and self.decision_date:
            self.effective_date = self.decision_date

        if self.status == "superseded" and not self.superseded_by:
            raise ValidationError({"superseded_by": _("Required when status is 'superseded'.")})

        if self.status == "revoked" and not self.revoked_by:
            raise ValidationError({"revoked_by": _("Required when status is 'revoked'.")})