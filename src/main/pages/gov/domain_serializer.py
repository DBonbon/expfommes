# src/main/pages/gov/domain_serializer.py
from rest_framework import serializers
from main.pages.gov.domain import DomainPage
from main.pages.gov.gov_unit import GovUnitPage
from main.pages.base_serializer import BasePageSerializer
from main.pages.gov.policy_serializer import _sibling_rank, _gov_unit_code


class DomainPageSerializer(BasePageSerializer):
    registry_items = serializers.SerializerMethodField()
    sub_units = serializers.SerializerMethodField()
    reference = serializers.SerializerMethodField()

    class Meta:
        model = DomainPage
        fields = [
            "intro", "is_constitutional_level", "show_in_frontend", "display_order", "notes",
            "registry_items", "sub_units", "reference",
        ] + BasePageSerializer.Meta.fields

    def get_reference(self, obj):
        ancestors = obj.get_ancestors().type(DomainPage).specific()
        parts = [str(_sibling_rank(a)) for a in ancestors]
        parts.append(str(_sibling_rank(obj)))
        chain = ".".join(parts)
        gov_unit_code = _gov_unit_code(obj)
        return f"{gov_unit_code}-{chain}" if gov_unit_code else chain

    def get_registry_items(self, obj):
        from main.pages.gov.policy import PolicyPage
        from main.pages.gov.decision import DecisionPage
        from main.pages.gov.domain import DomainPage

        request = self.context.get("request")
        type_filter = request.GET.get("type") if request else None

        qs = obj.get_descendants().live()
        if type_filter == "policy":
            qs = qs.type(PolicyPage)
        elif type_filter == "decision":
            qs = qs.type(DecisionPage)
        else:
            qs = qs.type(PolicyPage, DecisionPage)

        items = list(qs.specific())  # query 1 — already existed

        # query 2 — every DomainPage under obj, needed to rank intermediate domains
        domains = list(obj.get_descendants().type(DomainPage).specific())
        domains_by_path = {d.path: d for d in domains}
        domains_by_path[obj.path] = obj

        # query 3 — batch-fetch every distinct immediate parent these items/domains need,
        # in ONE query instead of one query per node
        step = DomainPage.steplen
        needed_parent_paths = {p.path[:-step] for p in items + domains}
        fetched_parents = DomainPage.objects.filter(path__in=needed_parent_paths).specific()
        for p in fetched_parents:
            domains_by_path.setdefault(p.path, p)

        def rank_within(siblings, target):
            ordered = sorted(siblings, key=lambda p: (p.display_order, p.pk))
            return next((i for i, p in enumerate(ordered, start=1) if p.pk == target.pk), None)

        def sibling_group(node, pool):
            parent_path = node.path[:-step]
            return [n for n in pool if n.path[:-step] == parent_path]

        # obj's own prefix — computed once, not per item
        obj_ancestors = [d for d in obj.get_ancestors().type(DomainPage).specific() if not d.is_constitutional_level]
        prefix = [str(rank_within(sibling_group(a, domains_by_path.values()), a)) for a in obj_ancestors]
        if not obj.is_constitutional_level:
            prefix.append(str(rank_within(sibling_group(obj, domains_by_path.values()), obj)))

        gov_unit_code = _gov_unit_code(obj)

        result = []
        for i in items:
            entry = {"id": i.id, "title": i.title, "url": i.get_url(), "type": i.specific_class.__name__}
            if isinstance(i, PolicyPage):
                entry["display_order"] = i.display_order
                path_segments = list(prefix)
                # intermediate domains between obj and this rule, folders excluded
                for a in i.get_ancestors().type(DomainPage).specific():
                    if a.pk != obj.pk and not a.is_constitutional_level and a.path.startswith(obj.path):
                        path_segments.append(str(rank_within(sibling_group(a, domains_by_path.values()), a)))
                path_segments.append(str(rank_within([x for x in items if isinstance(x, PolicyPage)], i)))
                chain = ".".join(path_segments)
                entry["reference"] = f"{gov_unit_code}-{chain}" if gov_unit_code else chain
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