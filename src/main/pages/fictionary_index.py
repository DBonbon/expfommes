from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from rest_framework import serializers
from wagtail.models import Page
from wagtail.rich_text import expand_db_html
from main.blocks.blocks import BodyBlock
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel, FieldRowPanel
from ..mixins import ProjectItemMixin  # ← Import the mixin


from .base import BasePage

class FictionaryIndexPage(ProjectItemMixin, HeadlessPreviewMixin, BasePage):
    intro = RichTextField(blank=True, help_text="Describe your page, briefly")
    body = StreamField(BodyBlock(), use_json_field=True, default=list)

    content_panels = BasePage.content_panels + [
        FieldPanel('intro'),
        FieldPanel('body'),
    ]

    parent_page_types = ['HomePage', 'DevIndexPage']
    subpage_types = ['FictionaryPage']

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.FictionaryIndexPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("FictionaryIndex")