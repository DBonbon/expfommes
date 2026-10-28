# src/main/pages/fictionary.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from main.blocks.blocks import FictionaryItemBlock
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel, FieldRowPanel
from modelcluster.fields import ParentalManyToManyField
from django.forms import CheckboxSelectMultiple
from main.pages.base import PageKind
from .base import BasePage


class FictionaryPage(HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.DETAIL
    parent_page_types = ['FictionaryIndexPage', 'main.MemberPage']
    subpage_types = []

    body = StreamField(
        [("item", FictionaryItemBlock())],
        use_json_field=True,
        blank=True,
        default=list,
    )
    topics = ParentalManyToManyField(
        'main.TopicPage',
        blank=True,
        related_name='fictionarypage_set',
    )
    draft = RichTextField(
        blank=True,
        verbose_name="Draft",
        help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
    )
    
    content_panels = BasePage.content_panels + [
        FieldPanel('body'),
        FieldPanel("topics", widget=CheckboxSelectMultiple),
        FieldPanel("draft"),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.FictionaryPageSerializer"
    
    objects: PageManager

    class Meta:
        verbose_name = _("Fictionary")
