# main/pages/gov/specification_serializer.py
from main.pages.gov.specification import SpecificationPage
from rest_framework import serializers
from main.pages.base_serializer import BasePageSerializer
from main.pages.gov.numbering import build_reference, requirement_reference


def version_chain(spec):
    """All specifications chained by `supersedes`, oldest first (derived, never stored)."""
    chain, seen, node = [spec], {spec.pk}, spec
    while node.supersedes_id and node.supersedes_id not in seen:
        node = node.supersedes
        seen.add(node.pk)
        chain.insert(0, node)
    node = spec
    while True:
        nxt = node.superseded_by_spec.filter(live=True).exclude(pk__in=seen).order_by("pk").first()
        if nxt is None:
            break
        seen.add(nxt.pk)
        chain.append(nxt)
        node = nxt
    return chain


class SpecificationPageSerializer(BasePageSerializer):
    reference = serializers.SerializerMethodField()
    requirements = serializers.SerializerMethodField()
    progress = serializers.SerializerMethodField()
    version = serializers.SerializerMethodField()
    is_current = serializers.SerializerMethodField()
    versions = serializers.SerializerMethodField()

    def get_reference(self, obj):
        return build_reference(obj)

    @staticmethod
    def _evidence(pages):
        return [
            {"id": p.pk, "title": p.title, "reference": build_reference(p)}
            for p in pages
            if p.live
        ]

    def get_requirements(self, obj):
        return [
            {
                "number": r.number,
                "reference": requirement_reference(r),
                "title": r.title,
                "statement": r.statement,
                "assessment": r.assessment,
                "decisions": self._evidence(r.decisions.all()),
                "policies": self._evidence(r.policies.all()),
                "initiatives": self._evidence(r.initiatives.all()),
            }
            for r in obj.requirements.all()
        ]

    def get_progress(self, obj):
        states = [r.assessment for r in obj.requirements.all()]
        return {
            "total": len(states),
            "established": states.count("established"),
            "in_progress": states.count("in_progress"),
            "missing": states.count("missing"),
        }

    def get_version(self, obj):
        return [p.pk for p in version_chain(obj)].index(obj.pk) + 1

    def get_is_current(self, obj):
        return not obj.superseded_by_spec.filter(live=True).exists()

    def get_versions(self, obj):
        chain = version_chain(obj)
        last = len(chain) - 1
        return [
            {
                "id": p.pk, "version": i + 1, "title": p.title, "reference": build_reference(p),
                "status": p.status, "is_current": i == last, "is_this": p.pk == obj.pk,
            }
            for i, p in enumerate(chain)
            if p.live or p.pk == obj.pk
        ]

    class Meta(BasePageSerializer.Meta):
        model = SpecificationPage
        fields = BasePageSerializer.Meta.fields + [
            "summary", "body", "status", "priority", "number", "reference",
            "requirements", "progress", "version", "is_current", "versions",
        ]