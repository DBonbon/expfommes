# src/main/pages/gov/gov_landing.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel
from wagtail_headless_preview.models import HeadlessPreviewMixin

from main.blocks.page_blocks import HomePageStoryBlock
from main.pages.base import BasePage
from main.pages.base import PageKind


class GovLandingPage(HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.HOME
    """
    Dedicated root for a governance registry: exactly one PolicyIndexPage and one
    GovUnitIndexPage live under it. One instance is allowed under HomePage (the
    Fommes registry) and one under each MemberPage (a member's own registry, once
    governance_enabled is turned on for them - see MemberPage.governance_enabled
    and the phase gate added in the next step).
    """
    is_sidebar_root = True

    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))
    body = StreamField(HomePageStoryBlock(), use_json_field=True, default=list, blank=True, collapsed=True)
    draft = RichTextField(
        blank=True,
        verbose_name="Draft",
        help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
    )

    parent_page_types = ['main.HomePage', 'main.MemberPage']
    subpage_types = ['main.PolicyIndexPage', 'main.GovUnitIndexPage']
    max_count_per_parent = 1

    @classmethod
    def can_create_at(cls, parent):
        """
        Same as the default check, plus: when the parent is a MemberPage, that
        member must have governance_enabled turned on. Off by default - a member
        only gets their own governance root once a superuser (or, later, a points
        threshold) flips the flag. Fommes's own root under HomePage is unaffected.
        """
        if not super().can_create_at(parent):
            return False

        from main.pages.member import MemberPage

        parent = parent.specific
        if isinstance(parent, MemberPage) and not parent.governance_enabled:
            return False

        return True

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel("body"),
        FieldPanel("draft"),
    ]
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.gov.gov_landing_serializer.GovLandingPageSerializer"
    objects: PageManager

    class Meta:
        verbose_name = _("Governance Landing")
