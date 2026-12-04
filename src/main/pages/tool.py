# src/main/pages/tool.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import StreamField
from wagtail.admin.panels import FieldPanel
from main.blocks.blocks import AppMetaBlock
from main.blocks.page_blocks import DevBlock
from django.db import models
from django.conf import settings
from main.pages.base import PageKind
from .base import BasePage
from main.mixins import ToolItemMixin, NotUnderMemberTreeMixin
from wagtail.fields import RichTextField
from modelcluster.fields import ParentalManyToManyField
from django.forms import CheckboxSelectMultiple


class ToolPage(NotUnderMemberTreeMixin, ToolItemMixin, HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.CONTENT
    intro = models.CharField(max_length=255, blank=True, null=True)
    body = StreamField(DevBlock(), use_json_field=True, default=list, blank=True)
    meta = StreamField(
        [("meta", AppMetaBlock())],
        use_json_field=True,
        blank=True,
        default=list,
        verbose_name="Meta info: language, release date, developers, status"
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="Tool_pages"
    )
    draft = RichTextField(
        blank=True,
        verbose_name="Draft",
        help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
    )

    topics = ParentalManyToManyField(
        'main.TopicPage',
        blank=True,
        related_name='toolpage_set',
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel("body"),
        FieldPanel("meta"),
        FieldPanel("author"),
        FieldPanel("topics", widget=CheckboxSelectMultiple),
        FieldPanel("draft"),
    ]

    parent_page_types = ['SectionLandingPage']
    subpage_types = []
    subpage_types = []
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.ToolPageSerializer"
    objects: PageManager

    class Meta:
        verbose_name = _("Tool")