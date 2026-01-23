from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel, FieldRowPanel

from .base import BasePage


class ToolIndexPage(HeadlessPreviewMixin, BasePage):

    intro = RichTextField(blank=True, help_text="Describe your page, briefly")

    content_panels = BasePage.content_panels + [
        FieldPanel('intro'),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.ToolIndexPageSerializer"

    parent_page_types = ['HomePage']
    subpage_types = [
        'ToolPage',
        'FictionaryIndexPage',
        'FendAppPage',
        ]

    objects: PageManager

    class Meta:
        verbose_name = _("ToolIndex")
