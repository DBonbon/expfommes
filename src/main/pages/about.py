from django.db import models
from django.utils.translation import gettext_lazy as _
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel
from wagtail_headless_preview.models import HeadlessPreviewMixin, HeadlessMixin
from main.blocks.page_blocks import HomePageStoryBlock

from .base import BasePage


class AboutPage(HeadlessPreviewMixin, BasePage):
    subpage_types = ["PlatformPage", "ContactPage", "UtilityPage"]

    intro1 = RichTextField(blank=True, help_text="Describe your page, briefly")
    body = StreamField(HomePageStoryBlock(), use_json_field=True, blank=True, default=list, collapsed=True)
    image = models.ForeignKey(
        "customimage.CustomImage",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        help_text=_(
            "If you want to override the image used on Facebook for"
        ),
        related_name="+",
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("intro1"),
        FieldPanel("body"),
        FieldPanel("image"),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.AboutPageSerializer"

    class Meta:
        verbose_name = _("About")
