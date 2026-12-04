# src/main/pages/section/section_index.py
from django.utils.translation import gettext_lazy as _
from django.db import models  # add this if not already imported
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel
from main.pages.base import BasePage
from main.pages.base import PageKind
from django.forms import CheckboxSelectMultiple
from modelcluster.fields import ParentalManyToManyField


class SectionIndexPage(HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.LISTING

    PAGE_TYPE_CHOICES = [
        ('article', 'Article'),
        ('tool', 'Tool'),
        ('project', 'Project'),
        ('topic', 'Topic'),
    ]

    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))
    page_type = models.CharField(
        max_length=20,
        choices=PAGE_TYPE_CHOICES,
        blank=True,
        null=True,
        verbose_name=_("Page type"),
        help_text="Type of pages to fetch and display as children.",
    )
    draft = RichTextField(
        blank=True,
        verbose_name="Draft",
        help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
    )
    show_author_articles = models.BooleanField(
    default=False,
    help_text="Show all articles belonging to the author who owns this page's branch.",
    )
    filter_topics = ParentalManyToManyField(
        'main.TopicPage',
        blank=True,
        related_name='+',
        help_text="Show all live articles tagged with any of these topics (site-wide).",
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel("page_type"),
        FieldPanel("show_author_articles"),
        FieldPanel("filter_topics", widget=CheckboxSelectMultiple),
        FieldPanel("draft"),
    ]
    extra_panels = BasePage.extra_panels

    parent_page_types = ['SectionLandingPage', 'SectionContentPage', 'MemberPage', 'GovUnitPage', 'MembersIndexPage']
    subpage_types = []
    serializer_class = "main.pages.SectionIndexPageSerializer"
    objects: PageManager

    class Meta:
        verbose_name = _("Section Index")