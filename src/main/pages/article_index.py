from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel

from .base import BasePage


class ArticleIndexPage(HeadlessPreviewMixin, BasePage):
    parent_page_types = ['HomePage']
    subpage_types = []

    intro = RichTextField(blank=True, help_text="Describe yourself, briefly")

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
    ]
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.ArticleIndexPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("ArticleIndex")
