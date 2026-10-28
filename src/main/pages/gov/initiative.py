# main/pages/gov/initiative.py
from django.db import models
from django.utils.translation import gettext_lazy as _
from wagtail.admin.panels import FieldPanel
from wagtail.fields import RichTextField
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtailautocomplete.edit_handlers import AutocompletePanel

from main.pages.base import BasePage
from main.pages.base import PageKind
from main.pages.gov.numbering import NumberedPageMixin
from main.pages.gov.specification import STATUS_CHOICES as SPEC_STATUS_CHOICES, PRIORITY_CHOICES


STATUS_CHOICES = SPEC_STATUS_CHOICES + [("active", _("Active"))]


class InitiativePage(NumberedPageMixin, HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.CONTENT
    number_kind = "initiative"
    parent_page_types = ["main.SpecificationPage"]
    subpage_types = []

    summary = models.CharField(max_length=300)
    body = RichTextField(blank=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="proposed")
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default="normal")
    sequence = models.PositiveIntegerField(null=True, blank=True)

    dependencies = models.ManyToManyField(
        "self", blank=True, symmetrical=False, related_name="dependents",
        help_text=_("Other initiatives this one depends on."),
    )

    legal_refs = models.ManyToManyField(
        "main.DecisionPage", blank=True, related_name="adopted_initiatives",
    )
    status_ref = models.ForeignKey(
        "main.DecisionPage", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
    )
    supersedes = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.SET_NULL, related_name="superseded_by_init",
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("summary"),
        FieldPanel("body"),
        FieldPanel("status"),
        FieldPanel("priority"),
        FieldPanel("sequence"),
        AutocompletePanel("dependencies", target_model="main.InitiativePage"),
        AutocompletePanel("legal_refs", target_model="main.DecisionPage"),
        AutocompletePanel("status_ref", target_model="main.DecisionPage"),
        AutocompletePanel("supersedes", target_model="main.InitiativePage"),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.gov.initiative_serializer.InitiativePageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Initiative")