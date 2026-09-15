# src/main/pages/auth/profile.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin

from ..base import BasePage


class ProfilePage(HeadlessPreviewMixin, BasePage):
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.ProfilePageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Profile")
