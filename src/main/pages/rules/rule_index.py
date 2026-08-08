from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin

from main.pages.base import BasePage


class RuleIndexPage(HeadlessPreviewMixin, BasePage):
    subpage_types = ["main.RulePage"]
    parent_page_types = ["main.SectionContentPage"]  # unverified — see note below

    objects: PageManager

    serializer_class = "main.pages.rules.rule_index_serializer.RuleIndexPageSerializer"

    class Meta:
        verbose_name = _("Rule Index Page")