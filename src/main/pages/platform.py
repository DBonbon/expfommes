# src/main/pages/home.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel, FieldRowPanel
from main.blocks.page_blocks import PillarBlock, HomePageStoryBlock
from .base import BasePage

class PlatformPage(HeadlessPreviewMixin, BasePage):
    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))

    sections = StreamField(HomePageStoryBlock(), use_json_field=True, blank=True, default=list, collapsed=True)
    body = StreamField(PillarBlock(), use_json_field=True, default=list, blank=True, collapsed=True)
    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel("sections"),
        FieldPanel("body"),
    ]
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.PlatformPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Platform")
