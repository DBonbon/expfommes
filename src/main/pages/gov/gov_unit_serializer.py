# src/main/pages/gov/gov_unit_serializer.py
from main.pages.gov.gov_unit import GovUnitPage
from main.pages.base_serializer import BasePageSerializer
from rest_framework import serializers


class MandateRefSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    url = serializers.SerializerMethodField()

    def get_url(self, obj):
        return obj.get_url()


class GovUnitPageSerializer(BasePageSerializer):
    legal_ref = MandateRefSerializer(read_only=True)

    class Meta:
        model = GovUnitPage
        fields = [
            "code",
            "legal_ref",
            "intro",
            "body",
            "draft",
        ] + BasePageSerializer.Meta.fields