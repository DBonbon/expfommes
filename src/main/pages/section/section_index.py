from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel
from main.pages.base import BasePage


class SectionIndexPage(HeadlessPreviewMixin, BasePage):
    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
    ]
    extra_panels = BasePage.extra_panels

    parent_page_types = ['SectionLandingPage', 'SectionContentPage']
    subpage_types = []

    serializer_class = "main.pages.SectionIndexPageSerializer"
    objects: PageManager

    class Meta:
        verbose_name = _("Section Index")