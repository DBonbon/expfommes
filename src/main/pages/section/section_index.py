from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel
from main.pages.base import BasePage


class SectionIndexPage(HeadlessPreviewMixin, BasePage):
    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))
    draft = RichTextField(
        blank=True,
        verbose_name="Draft",
        help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel("draft"),
    ]
    extra_panels = BasePage.extra_panels

    parent_page_types = ['SectionLandingPage', 'SectionContentPage']
    subpage_types = []

    serializer_class = "main.pages.SectionIndexPageSerializer"
    objects: PageManager

    class Meta:
        verbose_name = _("Section Index")