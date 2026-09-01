import re
from rest_framework import serializers
from main.pages.base_serializer import BasePageSerializer
from main.serializers import FootnotesSerializerMixin
from main.pages.gov.rule import RulePage


BADGE_COLOR_MAP = {"must": "red", "should": "amber", "may": "gray"}

FOOTNOTE_TAG_RE = re.compile(r'<footnote id="([0-9a-f-]{36})">')


class RulePageSerializer(FootnotesSerializerMixin, BasePageSerializer):
    tier = serializers.IntegerField()
    domain_path = serializers.SerializerMethodField()
    topic_tags = serializers.SerializerMethodField()
    bindingness = serializers.CharField()
    badge_color = serializers.SerializerMethodField()
    applies_to = serializers.JSONField()
    audience_scope = serializers.JSONField()
    legal_ref = serializers.SerializerMethodField()
    cross_links = serializers.SerializerMethodField()
    status = serializers.CharField()

    class Meta(BasePageSerializer.Meta):
        model = RulePage
        fields = BasePageSerializer.Meta.fields + [
            "tier", "domain_path", "topic_tags", "bindingness", "badge_color",
            "applies_to", "audience_scope",
            "content", "body_why", "body_how", "examples",
            "legal_ref", "cross_links", "status",
            "footnotes",
        ]

    def get_domain_path(self, page):
        from main.pages.gov.domain import DomainPage
        ancestors = page.get_ancestors().type(DomainPage).specific()
        return [{"id": d.id, "title": d.title, "url": d.get_url()} for d in ancestors]

    def get_topic_tags(self, page):
        return list(page.topic_tags.names())

    def get_badge_color(self, page):
        if page.tier == 4:
            return "blue"
        return BADGE_COLOR_MAP.get(page.bindingness)

    def get_legal_ref(self, page):
        return [
            {"id": ref.id, "title": ref.title, "tier": ref.tier, "url": ref.get_url()}
            for ref in page.legal_ref.all()
        ]

    def get_cross_links(self, page):
        return [
            {
                "rule": {"id": b.value["rule"].id, "title": b.value["rule"].title, "url": b.value["rule"].get_url()},
                "relation_type": b.value["relation_type"],
            }
            for b in page.cross_links if b.value.get("rule")
        ]

    def get_footnotes(self, obj):
        ordered_uuids = []
        seen = set()

        for field_name in ("content", "body_why", "body_how"):
            stream = getattr(obj, field_name, None)
            if not stream:
                continue
            for block in stream:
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