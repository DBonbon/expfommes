# src/main/pages/fend_app.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail.fields import StreamField
from wagtail.admin.panels import FieldPanel
from wagtail_headless_preview.models import HeadlessPreviewMixin
from main.mixins import ToolItemMixin, NotUnderMemberTreeMixin
from wagtail.fields import RichTextField
from main.pages.base import PageKind
from .base import BasePage
from main.blocks.blocks_app import FendAppStreamBlock
from modelcluster.fields import ParentalManyToManyField
from django.forms import CheckboxSelectMultiple

class FendAppPage(NotUnderMemberTreeMixin, ToolItemMixin, HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.DETAIL
    parent_page_types = ['SectionLandingPage']
    subpage_types = []
    subpage_types = []

    body = StreamField(
        FendAppStreamBlock,
        blank=True,
        use_json_field=True,
        help_text="Add interactive applications (quizzes, tools, etc.)"
    )
    draft = RichTextField(
        blank=True,
        verbose_name="Draft",
        help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
    )
    topics = ParentalManyToManyField(
        'main.TopicPage',
        blank=True,
        related_name='fendapppage_set',
    )

    content_panels = BasePage.content_panels + [
        FieldPanel('body'),
        FieldPanel("topics", widget=CheckboxSelectMultiple),
        FieldPanel('draft'),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.FendAppPageSerializer"
    objects: PageManager

    class Meta:
        verbose_name = _("FendApp")