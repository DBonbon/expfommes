from rest_framework import serializers
from main.pages.gov.domain import DomainPage
from main.pages.gov.gov_unit import GovUnitPage
from main.pages.base_serializer import BasePageSerializer


class DomainPageSerializer(BasePageSerializer):
    registry_items = serializers.SerializerMethodField()
    sub_units = serializers.SerializerMethodField()

    class Meta:
        model = DomainPage
        fields = [
            "subtitle", "is_folder", "show_in_frontend",
            "registry_items", "sub_units",
        ] + BasePageSerializer.Meta.fields

    def get_registry_items(self, obj):
        from main.pages.gov.rule import RulePage
        from main.pages.gov.decision import DecisionPage

        request = self.context.get("request")
        type_filter = request.GET.get("type") if request else None

        qs = obj.get_descendants().live()
        if type_filter == "rule":
            qs = qs.type(RulePage)
        elif type_filter == "decision":
            qs = qs.type(DecisionPage)
        else:
            qs = qs.type(RulePage, DecisionPage)

        return [
            {"id": i.id, "title": i.title, "url": i.get_url(), "type": i.specific_class.__name__}
            for i in qs.specific()
        ]

    def get_sub_units(self, obj):
        parent = obj.get_parent()
        if not parent or not issubclass(parent.specific_class, GovUnitPage):
            return None  # not a Registry root — field doesn't apply here

        siblings = parent.specific.get_children().type(GovUnitPage).live().specific()
        return [
            {"id": g.id, "title": g.title, "code": g.code, "url": g.get_url()}
            for g in siblings
        ]