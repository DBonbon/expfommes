# src/main/pages/gov/gov_unit_index.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin

from main.pages.base import PageKind
from main.pages.base import BasePage


class GovUnitIndexPage(HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.LISTING
    parent_page_types = ["main.GovLandingPage"]
    subpage_types = ["main.GovUnitPage"]
    max_count_per_parent = 1
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.gov.gov_unit_index_serializer.GovUnitIndexPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Governmental Unit Index")    # ← max_count removed from here