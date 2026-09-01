from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin

from main.pages.base import BasePage


class DecisionIndexPage(HeadlessPreviewMixin, BasePage):
    subpage_types = ["main.DecisionPage"]
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.gov.decision_index_serializer.DecisionIndexPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("DecisionIndex")