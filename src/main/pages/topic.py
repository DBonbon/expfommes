# main/pages/topic.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel
from wagtail.search import index
from django.db import models
from .base import BasePage
from main.blocks.page_blocks import PillarBlock


TOPIC_TYPES = [
    ("concept",     _("Concept")),
    ("application", _("Application")),
    ("discussion",  _("Discussion")),
]


class TopicPage(HeadlessPreviewMixin, BasePage):
    parent_page_types = ['main.SectionLandingPage', 'main.SectionContentPage']
    subpage_types = []

    topic_type = models.CharField(
        max_length=20,
        choices=TOPIC_TYPES,
        blank=False,
        default="concept",
        help_text=_("Type of topic: concept, application, or discussion.")
    )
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
        related_name='topic_pages'
    )

    content_panels = BasePage.content_panels + [
        FieldPanel('topic_type'),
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

    serializer_class = "main.pages.TopicPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Topic")
        verbose_name_plural = _("Topics")