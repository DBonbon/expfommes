# src/main/pages/gov/gov_unit_index.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin

from main.pages.base import BasePage


class GovUnitIndexPage(HeadlessPreviewMixin, BasePage):
    parent_page_types = ["main.SectionContentPage", "main.SectionLandingPage"]
    subpage_types = ["main.GovUnitPage"]
    max_count = 1                                    # ← moved here
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.gov.gov_unit_index_serializer.GovUnitIndexPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Governmental Unit Index")    # ← max_count removed from here