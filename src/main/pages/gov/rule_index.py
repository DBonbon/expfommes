from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin

from main.pages.base import BasePage


class RuleIndexPage(HeadlessPreviewMixin, BasePage):
    subpage_types = ["main.DomainPage", "main.RulePage"]
    parent_page_types = ["main.SectionContentPage", "main.SectionLandingPage"]
    max_count = 1                                    # ← moved here

    objects: PageManager

    serializer_class = "main.pages.gov.rule_index_serializer.RuleIndexPageSerializer"

    class Meta:
        verbose_name = _("Rule Index Page")           # ← max_count removed from here