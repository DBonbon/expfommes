# src/main/pages/knowledge.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.admin.panels import FieldPanel, InlinePanel
from .base import BasePage
from wagtail.fields import RichTextField, StreamField
from modelcluster.fields import ParentalKey
from wagtail.models import Orderable
from main.blocks.page_blocks import HomePageStoryBlock


class KnowledgePage(HeadlessPreviewMixin, BasePage):
    parent_page_types = ['HomePage']
    subpage_types = ['KnowledgeAboutPage', 'KnowledgeArticleIndexPage', 'KnowledgeHubPage','KnowledgeSectionmPage']
    
    is_sidebar_root = True
    
    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))

    body = StreamField(HomePageStoryBlock(), use_json_field=True, default=list, blank=True, collapsed=True)

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel('body'),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.KnowledgePageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Knowledge")