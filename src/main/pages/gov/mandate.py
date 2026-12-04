# src/main/pages/gov/mandate.py
from django.conf import settings
from django.db import models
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


RECORD_TYPE_CHOICES = [
    ("delegation", "Delegation"),
    ("appointment", "Appointment"),
]

STATUS_CHOICES = [
    ("active", "Active"),
    ("revoked", "Revoked"),
]


class MandatePageForm(WagtailAdminPageForm):
    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("record_type") == "appointment":
            if not cleaned_data.get("person"):
                self.add_error("person", _("Required for an Appointment."))
            if not cleaned_data.get("role_title"):
                self.add_error("role_title", _("Required for an Appointment."))
        return cleaned_data


class MandatePage(NumberedPageMixin, HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.CONTENT
    number_kind = "mandate"
    number_scope = "body"
    parent_page_types = ["main.GovUnitPage", "main.DomainPage"]
    subpage_types = []
    base_form_class = MandatePageForm

    record_type = models.CharField(max_length=20, choices=RECORD_TYPE_CHOICES, default="delegation")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="active")

    legal_ref = models.ForeignKey(
        "main.DecisionPage", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
        help_text=_("Optional — the Decision authorizing this Delegation."),
    )

    person = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
        help_text=_("Required for Appointment."),
    )
    role_title = models.CharField(max_length=255, blank=True, help_text=_("Required for Appointment."))
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    governing_policy = models.ForeignKey(
        "main.PolicyPage", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
        help_text=_("Optional — the Policy/Procedure governing this appointment, if any."),
    )

    # --- Content ---
    mandate_text = RichTextField(
        blank=True,
        help_text=_(
            "The substance of the mandate: purpose, responsibilities, delegated authority, "
            "limitations and foundational standards."
        ),
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("record_type"),
        FieldPanel("status"),
        AutocompletePanel("legal_ref", target_model="main.DecisionPage"),
        FieldPanel("person"),
        FieldPanel("role_title"),
        FieldPanel("start_date"),
        FieldPanel("end_date"),
        AutocompletePanel("governing_policy", target_model="main.PolicyPage"),
        FieldPanel("mandate_text"),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.gov.mandate_serializer.MandatePageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Mandate")
        verbose_name_plural = _("Mandates")