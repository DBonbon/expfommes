# src/main/pages/base_serializer.py
from typing import List
from rest_framework import serializers
from wagtail import fields
from wagtail.api.v2 import serializers as wagtail_serializers
from wagtail.models import Locale
from wagtail.admin.templatetags.wagtailuserbar import wagtailuserbar
from django.middleware import csrf as csrf_middleware

from sitesettings.models import SiteSetting
from sitesettings.serializers import SiteSettingSerializer
from ..serializers import SeoSerializer
from .locale_serializer import LocaleSerializer
from main.pages.base import BasePage


class BasePageSerializer(serializers.ModelSerializer):
    serializer_field_mapping = (
        serializers.ModelSerializer.serializer_field_mapping.copy()
    )
    serializer_field_mapping.update(
        {fields.StreamField: wagtail_serializers.StreamField}
    )

    seo = serializers.SerializerMethodField()
    site_setting = serializers.SerializerMethodField()
    wagtail_userbar = serializers.SerializerMethodField()
    csrf_token = serializers.SerializerMethodField()

    layout_config = serializers.SerializerMethodField()
    sidebar = serializers.SerializerMethodField()

    class Meta:
        model = BasePage
        fields: List[str] = [
            "page_kind",
            "title",
            "last_published_at",
            "seo_title",
            "search_description",
            "seo",
            "site_setting",
            "wagtail_userbar",
            "csrf_token",
            "sidebar",
            "layout_config",
            "is_nav_group",
        ]

    # ----------------------------------------
    # Layout
    # ----------------------------------------

    def get_layout_config(self, page):
        root = page.resolve_sidebar_root()
        return {
            "has_sidebar": bool(root)
        }

    # ----------------------------------------
    # Sidebar
    # ----------------------------------------

    def get_sidebar(self, page):
        root = page.resolve_sidebar_root()
        if not root:
            return None

        return self.build_sidebar_tree(root)

    def build_sidebar_tree(self, root):
        children = root.get_children().live().public().specific()

        items = []

        for child in children:
            if not child.show_in_menus:
                continue

            items.append({
                "type": "link",
                "title": child.title,
                "url": child.url,
                "children": self.build_recursive_children(child)
            })

        return {
            "title": root.title,
            "rootUrl": root.url,
            "brand": self.build_sidebar_brand(root),
            "items": items
        }

    def build_recursive_children(self, page, depth=0, max_depth=3):
        if depth >= max_depth:
            return None

        subpages = page.get_children().live().public().specific()
        visible = [child for child in subpages if child.show_in_menus]

        if not visible:
            return None

        return [
            {
                "type": "link",
                "title": child.title,
                "url": child.url,
                "children": self.build_recursive_children(child, depth + 1, max_depth)
            }
            for child in visible
        ]

    def build_sidebar_brand(self, root):
        name = getattr(root, "brand_name", None) or root.title

        logo = None
        if hasattr(root, "logo") and root.logo:
            logo = {
                "url": root.logo.file.url,
                "alt": root.logo.title,
            }

        return {
            "name": name,
            "logo": logo
        }

    # ----------------------------------------
    # Existing helpers
    # ----------------------------------------

    def get_seo(self, page):
        return SeoSerializer(page).data

    def get_site_setting(self, page):
        site_setting = SiteSetting.for_site(page.get_site())
        return SiteSettingSerializer(site_setting).data

    def get_wagtail_userbar(self, page):
        request = self.context.get("request")
        if not request:
            return None

        if getattr(request, "in_preview_panel", False):
            return None

        html = wagtailuserbar({"request": request, "self": page})
        if not html:
            return None

        return {"html": html}

    def get_csrf_token(self, _obj):
        request = self.context.get("request")
        return request.COOKIES.get("csrftoken") or csrf_middleware.get_token(request)