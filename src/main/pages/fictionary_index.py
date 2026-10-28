# src/main/pages/fictionary_index.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from rest_framework import serializers
from wagtail.models import Page
from wagtail.rich_text import expand_db_html
from main.blocks.page_blocks import ArticleBlock
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel, FieldRowPanel
from main.mixins import ToolItemMixin, NotUnderMemberTreeMixin  # ← Import the mixin


from main.pages.base import PageKind
from .base import BasePage

class FictionaryIndexPage(NotUnderMemberTreeMixin, ToolItemMixin, HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.LISTING
    intro = RichTextField(blank=True, help_text="Describe your page, briefly")
    body = StreamField(ArticleBlock(), use_json_field=True, default=list)
    draft = RichTextField(
        blank=True,
        verbose_name="Draft",
        help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
    )

    content_panels = BasePage.content_panels + [
        FieldPanel('intro'),
        FieldPanel('body'),
        FieldPanel("draft"),
    ]

    parent_page_types = ['SectionLandingPage']
    subpage_types = ['FictionaryPage']
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.FictionaryIndexPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("FictionaryIndex")