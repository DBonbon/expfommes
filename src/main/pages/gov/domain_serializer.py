# src/main/pages/gov/domain_serializer.py
from rest_framework import serializers
from main.pages.gov.domain import DomainPage
from main.pages.gov.gov_unit import GovUnitPage
from main.pages.base_serializer import BasePageSerializer
from main.pages.gov.policy_serializer import _sibling_rank, _gov_unit_code
from main.pages.gov.numbering import build_reference, reference_flat, reference_from_parts, unit_code_for


class DomainPageSerializer(BasePageSerializer):
    registry_items = serializers.SerializerMethodField()
    sub_units = serializers.SerializerMethodField()
    reference = serializers.SerializerMethodField()

    class Meta:
        model = DomainPage
        fields = [
            "intro", "is_constitutional_level", "show_in_frontend", "display_order", "number", "notes",
            "registry_items", "sub_units", "reference",
        ] + BasePageSerializer.Meta.fields

    def get_reference(self, obj):
        return build_reference(obj)

    def get_registry_items(self, obj):
        from main.pages.gov.policy import PolicyPage
        from main.pages.gov.decision import DecisionPage

        request = self.context.get("request")
        type_filter = request.GET.get("type") if request else None

        qs = obj.get_descendants().live()
        if type_filter == "policy":
            qs = qs.type(PolicyPage)
        elif type_filter == "decision":
            qs = qs.type(DecisionPage)
        else:
            qs = qs.type(PolicyPage, DecisionPage)

        items = list(qs.specific())

        # Every Domain that can appear in a citation chain: obj, its ancestors, and all
        # Domains beneath it. Two queries in total, no per-item lookups.
        domains_by_path = {
            d.path: d
            for d in list(DomainPage.objects.ancestor_of(obj, inclusive=True))
            + list(DomainPage.objects.descendant_of(obj))
        }
        step = DomainPage.steplen
        unit_code = unit_code_for(obj)

        result = []
        for i in items:
            entry = {"id": i.id, "title": i.title, "url": i.get_url(), "type": i.specific_class.__name__}
            if isinstance(i, PolicyPage):
                entry["display_order"] = i.display_order
                entry["number"] = i.number
                ancestors = [
                    domains_by_path[i.path[: k * step]]
                    for k in range(1, i.depth)
                    if i.path[: k * step] in domains_by_path
                ]
                entry["reference"] = reference_from_parts("policy", i.number, ancestors, unit_code)
            elif isinstance(i, DecisionPage):
                entry["number"] = i.number
                entry["decision_date"] = i.decision_date.isoformat() if i.decision_date else None
                entry["reference"] = reference_flat("decision", i.number, unit_code)
            result.append(entry)
        return result

    def get_sub_units(self, obj):
        parent = obj.get_parent()
        if not parent or not issubclass(parent.specific_class, GovUnitPage):
            return None  # not a Registry root — field doesn't apply here

        siblings = parent.specific.get_children().type(GovUnitPage).live().specific()
        return [
            {"id": g.id, "title": g.title, "code": g.code, "url": g.get_url()}
            for g in siblings
        ]