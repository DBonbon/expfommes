# src/main/pages/auth/verification_sent.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin

from main.pages.base import PageKind
from ..base import BasePage


class VerificationSentPage(HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.FORM
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.VerificationSentPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("VerificationSent")
