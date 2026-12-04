# src/main/pages/auth/login.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin

from main.pages.base import PageKind
from ..base import BasePage


class LoginPage(HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.FORM
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.LoginPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Login")
