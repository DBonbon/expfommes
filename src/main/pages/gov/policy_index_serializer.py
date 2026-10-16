# src/main/pages/gov/policy_index_serializer.py
from rest_framework import serializers
from main.pages.base_serializer import BasePageSerializer
from main.pages.gov.policy_index import PolicyIndexPage


class PolicyIndexPageSerializer(BasePageSerializer):
    domains = serializers.SerializerMethodField()
    bodies = serializers.SerializerMethodField()

    class Meta(BasePageSerializer.Meta):
        model = PolicyIndexPage
        fields = BasePageSerializer.Meta.fields + ["domains", "bodies"]

    def get_domains(self, page):
        from main.pages.gov.domain import DomainPage
        children = page.get_children().type(DomainPage).live().specific()
        return [
            {"id": d.id, "title": d.title, "url": d.get_url(), "is_constitutional_level": d.is_constitutional_level}
            for d in children
        ]

    def get_bodies(self, page):
        from main.pages.gov.gov_unit import GovUnitPage
        # page is always a PolicyIndexPage; its parent is always its GovLandingPage
        # (see main/pages/gov/policy_index.py). Scoping to that root keeps a member's
        # bodies out of Fommes's own registry, and out of any other member's.
        gov_landing = page.get_parent()
        bodies = GovUnitPage.objects.live().descendant_of(gov_landing).specific()
        return [
            {"id": b.id, "title": b.title, "code": b.code, "url": b.get_url()}
            for b in bodies
        ]