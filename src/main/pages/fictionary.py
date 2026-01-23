from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from main.blocks.blocks import FictionaryItemBlock
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel, FieldRowPanel

from .base import BasePage


class FictionaryPage(HeadlessPreviewMixin, BasePage):
    parent_page_types = ['FictionaryIndexPage']
    subpage_types = []

    body = StreamField(
        [("item", FictionaryItemBlock())],
        use_json_field=True,
        blank=True,
        default=list,
    )
    
    content_panels = BasePage.content_panels + [
        FieldPanel('body'),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.FictionaryPageSerializer"
    
    objects: PageManager

    class Meta:
        verbose_name = _("Fictionary")
