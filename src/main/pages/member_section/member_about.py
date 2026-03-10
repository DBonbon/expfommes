from django.utils.translation import gettext_lazy as _
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel
from wagtail_headless_preview.models import HeadlessPreviewMixin

from main.blocks.page_blocks import AboutBlock
from main.pages.base import BasePage


class MemberAboutPage(HeadlessPreviewMixin, BasePage):
    # No subpages for now
    subpage_types = []

    intro = RichTextField(
        blank=True,
        help_text="Short introduction text"
    )

    body = StreamField(
        AboutBlock(),
        use_json_field=True,
        blank=True,
        default=list,
        collapsed=True,
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel("body"),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = (
        "main.pages.member_section.member_about_serializer.MemberAboutPageSerializer"
    )

    class Meta:
        verbose_name = _("Member About")