# src/main/pages/home.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel, FieldRowPanel
from main.blocks.page_blocks import HomePageStoryBlock

from .base import BasePage

class HomePage(HeadlessPreviewMixin, BasePage):
    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))

    sections = StreamField(HomePageStoryBlock(), use_json_field=True, blank=True, default=list, collapsed=True)
    draft = RichTextField(
        blank=True,
        verbose_name="Draft",
        help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
    )
    
    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel("sections"),
        FieldPanel("draft"),
    ]
    
    subpage_types = [
        'ArticleIndexPage',
        'AuthorsPage',
        'AboutPage',
        'ContactPage',
        'CategoriesPage',
        'DirectoryPage',
        'PlatformPage',
        'ProjectIndexPage',
        'ToolIndexPage',
        'KnowledgePage',
        'SectionLandingPage',
        ]
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.HomePageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Home")
