# src/main/pages/gov/gov_unit_index_serializer.py
from rest_framework import serializers
from main.pages.gov.gov_unit_index import GovUnitIndexPage
from main.pages.base_serializer import BasePageSerializer


class GovUnitIndexPageSerializer(BasePageSerializer):
    bodies = serializers.SerializerMethodField()

    class Meta:
        model = GovUnitIndexPage
        fields = BasePageSerializer.Meta.fields + ["bodies"]

    def get_bodies(self, page):
        from main.pages.gov.gov_unit import GovUnitPage
        children = page.get_children().type(GovUnitPage).live().specific()
        return [
            {"id": b.id, "title": b.title, "code": b.code, "url": b.get_url()}
            for b in children
        ]