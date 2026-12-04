# src/main/pages/gov/policy_index.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin

from main.pages.base import PageKind
from main.pages.base import BasePage


class PolicyIndexPage(HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.LISTING
    subpage_types = ["main.DomainPage", "main.PolicyPage"]
    parent_page_types = ["main.GovLandingPage"]
    max_count_per_parent = 1

    objects: PageManager

    serializer_class = "main.pages.gov.policy_index_serializer.PolicyIndexPageSerializer"

    class Meta:
        verbose_name = _("Policy Index Page")           # ← max_count removed from here