from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel
from .base import BasePage


class UtilityPage(HeadlessPreviewMixin, BasePage):
    text = RichTextField(blank=True)

    content_panels = BasePage.content_panels + [
        FieldPanel('text', classname='full'),
        # FieldPanel('body', classname='full'),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.UtilityPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Utility")

