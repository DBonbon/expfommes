# src/main/pages/gov/policy_serializer.py
import re
from rest_framework import serializers
from main.pages.base_serializer import BasePageSerializer
from main.serializers import FootnotesSerializerMixin
from main.pages.gov.policy import PolicyPage


BADGE_COLOR_MAP = {"must": "red", "should": "amber", "may": "gray"}

FOOTNOTE_TAG_RE = re.compile(r'<footnote id="([0-9a-f-]{36})">')


def _gov_unit_code(page):
    """Nearest GovUnitPage ancestor's `code`, or None if this page has no
    such ancestor (e.g. Constitution/Principles sitting directly under
    PolicyIndexPage — those stay unprefixed)."""
    from main.pages.gov.gov_unit import GovUnitPage
    ancestor = page.get_ancestors().type(GovUnitPage).specific().last()
    return ancestor.code if ancestor else None


def _sibling_rank(page):
    """1-based rank of `page` among same-type siblings, ordered by
    display_order (pk as a stable tiebreak for equal values). Both
    DomainPage and PolicyPage carry display_order, so this works for either."""
    model_class = type(page)
    siblings = page.get_siblings(inclusive=True).type(model_class).specific()
    ordered = sorted(siblings, key=lambda p: (p.display_order, p.pk))
    for idx, p in enumerate(ordered, start=1):
        if p.pk == page.pk:
            return idx
    return None  # shouldn't happen — page wasn't found among its own siblings


class PolicyPageSerializer(FootnotesSerializerMixin, BasePageSerializer):
    tier = serializers.IntegerField()
    domain_path = serializers.SerializerMethodField()
    reference = serializers.SerializerMethodField()
    topic_tags = serializers.SerializerMethodField()
    bindingness = serializers.CharField()
    badge_color = serializers.SerializerMethodField()
    applies_to = serializers.JSONField()
    audience_scope = serializers.JSONField()
    legal_ref = serializers.SerializerMethodField()
    cross_links = serializers.SerializerMethodField()
    status = serializers.CharField()

    class Meta(BasePageSerializer.Meta):
        model = PolicyPage
        fields = BasePageSerializer.Meta.fields + [
            "tier", "domain_path", "reference", "display_order",
            "topic_tags", "bindingness", "badge_color",
            "applies_to", "audience_scope",
            "content", "body_why", "body_how", "examples",
            "legal_ref", "cross_links", "status",
            "footnotes",
        ]

    def get_domain_path(self, page):
        from main.pages.gov.domain import DomainPage
        ancestors = page.get_ancestors().type(DomainPage).specific()
        return [{"id": d.id, "title": d.title, "url": d.get_url()} for d in ancestors]

    def get_reference(self, page):
        from main.pages.gov.domain import DomainPage
        ancestors = page.get_ancestors().type(DomainPage).specific()
        numbered_ancestors = [d for d in ancestors if not d.is_constitutional_level]
        parts = [str(_sibling_rank(d)) for d in numbered_ancestors]
        parts.append(str(_sibling_rank(page)))
        chain = ".".join(parts)
        gov_unit_code = _gov_unit_code(page)
        return f"{gov_unit_code}-{chain}" if gov_unit_code else chain

    def get_topic_tags(self, page):
        return list(page.topic_tags.names())

    def get_badge_color(self, page):
        return BADGE_COLOR_MAP.get(page.bindingness)

    def get_legal_ref(self, page):
        return [
            {"id": ref.id, "title": ref.title, "tier": ref.tier, "url": ref.get_url()}
            for ref in page.legal_ref.all()
        ]

    def get_cross_links(self, page):
        return [
            {
                "policy": {"id": b.value["rule"].id, "title": b.value["rule"].title, "url": b.value["rule"].get_url()},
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
