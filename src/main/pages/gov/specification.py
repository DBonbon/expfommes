# main/pages/gov/specification.py
from django.db import models
from django.utils.translation import gettext_lazy as _
from wagtail.admin.panels import FieldPanel
from wagtail.fields import RichTextField
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtailautocomplete.edit_handlers import AutocompletePanel

from main.pages.base import BasePage
from main.pages.gov.numbering import NumberedPageMixin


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
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.gov.specification_serializer.SpecificationPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Specification")