from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from main.blocks.page_blocks import PillarBlock
from main.pages.base import BasePage
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel

class KnowledgeSectionPage(HeadlessPreviewMixin, BasePage):
    subpage_types = ['KnowledgeSectionPage']
    
    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))
    body = StreamField(PillarBlock(), use_json_field=True, default=list, blank=True, collapsed=True)

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel('body'),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.knowledge_section.knowledge_section_serializer.KnowledgeSectionPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("KnowledgeSection")
