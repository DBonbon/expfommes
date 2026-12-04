# main/pages/gov/specification_index.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin

from main.pages.base import BasePage
from main.pages.base import PageKind


class SpecificationIndexPage(HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.LISTING
    subpage_types = ["main.SpecificationPage"]
    parent_page_types = ["main.GovUnitPage"]
    max_count_per_parent = 1

    objects: PageManager

    serializer_class = "main.pages.gov.specification_index_serializer.SpecificationIndexPageSerializer"

    class Meta:
        verbose_name = _("Specification Index Page")