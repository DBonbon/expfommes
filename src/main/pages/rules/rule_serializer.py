import re
from rest_framework import serializers
from main.pages.base_serializer import BasePageSerializer
from main.serializers import FootnotesSerializerMixin
from main.pages.rules.rule import RulePage


BADGE_COLOR_MAP = {"must": "red", "should": "amber", "may": "gray"}

FOOTNOTE_TAG_RE = re.compile(r'<footnote id="([0-9a-f-]{36})">')


class RulePageSerializer(FootnotesSerializerMixin, BasePageSerializer):
    tier = serializers.IntegerField()
    category = serializers.SerializerMethodField()
    subsection = serializers.SerializerMethodField()
    topic_tags = serializers.SerializerMethodField()
    bindingness = serializers.CharField()
    badge_color = serializers.SerializerMethodField()
    applies_to = serializers.JSONField()
    audience_scope = serializers.JSONField()
    summary_short = serializers.CharField()
    principle_refs = serializers.SerializerMethodField()
    legal_ref = serializers.SerializerMethodField()
    cross_links = serializers.SerializerMethodField()
    status = serializers.CharField()
    number_label = serializers.SerializerMethodField()

    class Meta(BasePageSerializer.Meta):
        model = RulePage
        fields = BasePageSerializer.Meta.fields + [
            "tier", "category", "subsection", "topic_tags", "bindingness", "badge_color",
            "applies_to", "audience_scope", "summary_short",
            "body_what", "body_why", "body_how", "examples",
            "principle_refs", "legal_ref", "cross_links", "status",
            "footnotes", "number_label",
        ]

    def get_category(self, page):
        if not page.category:
            return None
        return {"label": page.category.label, "slug": page.category.slug}

    def get_subsection(self, page):
        if not page.subsection_ref:
            return None
        return {
            "label": page.subsection_ref.label,
            "order": page.subsection_ref.order,
        }

    def get_topic_tags(self, page):
        return list(page.topic_tags.names())

    def get_badge_color(self, page):
        return BADGE_COLOR_MAP.get(page.bindingness)

    def get_principle_refs(self, page):
        if page.tier not in (2, 3):
            return []
        return [{"id": p.id, "title": p.title, "url": p.get_url()} for p in page.principle_refs.all()]

    def get_legal_ref(self, page):
        if not page.legal_ref:
            return None
        return {"id": page.legal_ref.id, "title": page.legal_ref.title, "url": page.legal_ref.get_url()}

    def get_cross_links(self, page):
        return [
            {
                "rule": {"id": b.value["rule"].id, "title": b.value["rule"].title, "url": b.value["rule"].get_url()},
                "relation_type": b.value["relation_type"],
            }
            for b in page.cross_links if b.value.get("rule")
        ]

    def get_number_label(self, page):
        if not page.category:
            return None
        parts = [str(page.category.order)]
        if page.subsection_ref:
            parts.append(str(page.subsection_ref.order))
        parts.append(str(page.display_order))
        return ".".join(parts)

    # ----------------------------------------
    # Footnotes — overrides FootnotesSerializerMixin.get_footnotes.
    # The shared mixin assumes a single `obj.body` StreamField (as on
    # ArticlePage/SectionContentPage); RulePage splits content across
    # body_what/body_why/body_how, so we scan all three, in a fixed
    # order, with one continuous counter — same numbering contract
    # as D-034, just sourced from three fields instead of one.
    # ----------------------------------------
    def get_footnotes(self, obj):
        ordered_uuids = []
        seen = set()

        for field_name in ("body_what", "body_why", "body_how"):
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