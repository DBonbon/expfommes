# src/main/pages/section/section_content.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel, InlinePanel
from main.blocks.page_blocks import PillarBlock
from main.pages.base import BasePage
from main.pages.base import PageKind
from modelcluster.fields import ParentalManyToManyField
from django.forms import CheckboxSelectMultiple
from main.forms import TopicsFilteredForm


class SectionContentPage(HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.HUB
    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))
    body = StreamField(PillarBlock(), use_json_field=True, default=list, blank=True, collapsed=True)
    draft = RichTextField(
        blank=True,
        verbose_name="Draft",
        help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
    )
    topics = ParentalManyToManyField(
        'main.TopicPage',
        blank=True,
        related_name='sectioncontentpage_set',
    )

    base_form_class = TopicsFilteredForm

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel("body"),
        InlinePanel('footnotes', label='Footnotes'),
        FieldPanel("topics", widget=CheckboxSelectMultiple),
        FieldPanel("draft"),
    ]
    extra_panels = BasePage.extra_panels
    parent_page_types = ['SectionLandingPage', 'SectionContentPage', 'MemberPage', 'GovUnitPage', 'MembersIndexPage']
    subpage_types = [
        'SectionContentPage',
        'SectionIndexPage',
        'TopicPage',
        'ArticlePage',
    ]
    serializer_class = "main.pages.SectionContentPageSerializer"
    objects: PageManager

    class Meta:
        verbose_name = _("Section Content")