from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel

from main.pages.base import BasePage


class MemberArticleIndexPage(HeadlessPreviewMixin, BasePage):
    subpage_types = [
        'ArticlePage',
    ]

    intro = RichTextField(
        blank=True,
        help_text="Intro text for this member's articles"
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = (
        "main.pages.member_section.member_articleindex_serializer.MemberArticleIndexPageSerializer"
    )

    objects: PageManager

    class Meta:
        verbose_name = _("Member Article Index")
