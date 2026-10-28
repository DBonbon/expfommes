# src/main/pages/members_index.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.admin.panels import FieldPanel
from wagtail.fields import RichTextField
from main.pages.base import PageKind
from .base import BasePage


class MembersIndexPage(HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.LISTING
    parent_page_types = ['HomePage']
    subpage_types = [
        "MemberPage",
        "SectionLandingPage",
        "SectionIndexPage",
        "SectionContentPage",
        ]

    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
    ]
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.MembersIndexPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Members")
