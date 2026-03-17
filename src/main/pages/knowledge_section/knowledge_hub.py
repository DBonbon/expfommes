from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from main.blocks.page_blocks import HomePageStoryBlock
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel
from main.pages.base import BasePage


class KnowledgeHubPage(HeadlessPreviewMixin, BasePage):
    subpage_types = ['KnowledgeAboutPage', 'KnowledgeArticleIndexPage', 'KnowledgeHubPage','KnowledgeSectionPage']
    
    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))
    body = StreamField(HomePageStoryBlock(), use_json_field=True, default=list, blank=True, collapsed=True)
    
    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel('body'),
    ]

    extra_panels = BasePage.extra_panels

    serializer_class = "main.pages.knowledge_section.knowledge_hub_serializer.KnowledgeHubPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("KnowledgeHub")
