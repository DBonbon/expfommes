# src/main/pages/section/section_landing.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel
from main.blocks.page_blocks import HomePageStoryBlock
from main.pages.base import BasePage
from main.pages.base import PageKind
from modelcluster.fields import ParentalManyToManyField
from django.forms import CheckboxSelectMultiple

class SectionLandingPage(HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.HOME
    is_sidebar_root = True
    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))
    body = StreamField(HomePageStoryBlock(), use_json_field=True, default=list, blank=True, collapsed=True)
    draft = RichTextField(
        blank=True,
        verbose_name="Draft",
        help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
    )
    topics = ParentalManyToManyField(
        'main.TopicPage',
        blank=True,
        related_name='sectionlandingpage_set',
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel("body"),
        FieldPanel("topics", widget=CheckboxSelectMultiple),
        FieldPanel("draft"),
    ]
    extra_panels = BasePage.extra_panels
    parent_page_types = ['HomePage', 'SectionLandingPage', 'MemberPage', 'MembersIndexPage']
    subpage_types = [
        'SectionLandingPage',
        'SectionContentPage',
        'SectionIndexPage',
        'FictionaryIndexPage',
        'FendAppPage',
        'ProjectPage',
        'ToolPage',
        'TopicPage',
        'ArticlePage',
    ]
    serializer_class = "main.pages.SectionLandingPageSerializer"
    objects: PageManager

    class Meta:
        verbose_name = _("Section Landing")