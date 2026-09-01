from rest_framework import serializers
from main.pages.base_serializer import BasePageSerializer
from main.pages.gov.rule_index import RuleIndexPage


class RuleIndexPageSerializer(BasePageSerializer):
    domains = serializers.SerializerMethodField()
    bodies = serializers.SerializerMethodField()

    class Meta(BasePageSerializer.Meta):
        model = RuleIndexPage
        fields = BasePageSerializer.Meta.fields + ["domains", "bodies"]

    def get_domains(self, page):
        from main.pages.gov.domain import DomainPage
        children = page.get_children().type(DomainPage).live().specific()
        return [
            {"id": d.id, "title": d.title, "url": d.get_url(), "is_folder": d.is_folder}
            for d in children
        ]

    def get_bodies(self, page):
        from main.pages.gov.gov_unit import GovUnitPage
        bodies = GovUnitPage.objects.live().specific()
        return [
            {"id": b.id, "title": b.title, "code": b.code, "url": b.get_url()}
            for b in bodies
        ]