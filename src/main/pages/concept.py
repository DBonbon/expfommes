from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager, Orderable
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel, InlinePanel
from wagtail.search import index
from django.db import models
from django.core.exceptions import ValidationError
from modelcluster.fields import ParentalKey

from .base import BasePage
from main.blocks.page_blocks import PillarBlock


class ConceptPage(HeadlessPreviewMixin, BasePage):
    parent_page_types = ['SectionLandingPage', 'SectionContentPage']
    subpage_types = []

    summary = RichTextField(
        blank=True,
        help_text="2-4 sentences. Used in modal and inline previews."
    )
    body = StreamField(PillarBlock(), use_json_field=True, blank=True, default=list)
    diagram = models.ForeignKey(
        'customdocument.CustomDocument',
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name='+',
        help_text="Optional SVG diagram. Upload via Documents."
    )
    group = models.ForeignKey(
        'main.TaxonomyGroup',
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name='concept_pages'
    )

    content_panels = BasePage.content_panels + [
        FieldPanel('group'),
        FieldPanel('summary'),
        FieldPanel('body'),
        FieldPanel('diagram'),
    ]

    search_fields = BasePage.search_fields + [
        index.SearchField('summary'),
        index.SearchField('body'),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.ConceptPageSerializer"
    objects: PageManager

    class Meta:
        verbose_name = _("Concept")
        verbose_name_plural = _("Concepts")
