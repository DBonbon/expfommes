# src/main/serializers.py
import re
from rest_framework import serializers
from wagtail.models import Site
from sitesettings.models import SiteSetting
from sitesettings.serializers import SiteSettingSerializer
from .pages import BasePage


FOOTNOTE_TAG_RE = re.compile(r'<footnote id="([0-9a-f-]{36})">')


class FootnotesSerializerMixin(serializers.Serializer):
    """
    Adds a `footnotes` field, numbered by order of first appearance in
    `body`, to any page serializer whose model has a `body` StreamField
    using RichTextBlockWithFootnotes (or a subclass of it).
    """
    footnotes = serializers.SerializerMethodField()

    def get_footnotes(self, obj):
        ordered_uuids = []
        seen = set()
        for block in obj.body:
            source = getattr(block.value, "source", None)
            if not source:
                continue
            for match in FOOTNOTE_TAG_RE.findall(source):
                if match not in seen:
                    seen.add(match)
                    ordered_uuids.append(match)

        footnotes_by_uuid = {str(fn.uuid): fn for fn in obj.footnotes.all()}

        return [
            {
                "uuid": str(footnotes_by_uuid[uid].uuid),
                "text": footnotes_by_uuid[uid].text,
                "index": i,
            }
            for i, uid in enumerate(ordered_uuids, start=1)
            if uid in footnotes_by_uuid
        ]


class NotFoundPageSerializer(serializers.Serializer):
    exception = serializers.CharField()
    site_setting = serializers.SerializerMethodField()

    def get_site_setting(self, _page):
        request = self.context["request"]
        site = Site.find_for_request(request)
        site_setting = SiteSetting.for_site(site)
        return SiteSettingSerializer(site_setting).data


class SeoSerializer(serializers.ModelSerializer):
    seo_og_image = serializers.SerializerMethodField()
    seo_twitter_image = serializers.SerializerMethodField()

    class Meta:
        model = BasePage
        fields = [
            "seo_og_image",
            "seo_html_title",
            "seo_meta_description",
            "seo_og_title",
            "seo_og_description",
            "seo_og_url",
            "seo_og_type",
            "seo_twitter_title",
            "seo_twitter_description",
            "seo_twitter_image",
            "seo_meta_robots",
            "seo_canonical_link",
        ]

    def get_seo_og_image(self, page):
        root_url = page.get_site().root_url
        image = page.seo_og_image
        if not image:
            return None
        return f"{root_url}{image}"

    def get_seo_twitter_image(self, page):
        root_url = page.get_site().root_url
        image = page.seo_twitter_image
        if not image:
            return None
        return f"{root_url}{image}"