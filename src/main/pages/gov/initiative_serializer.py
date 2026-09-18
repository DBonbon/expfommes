# main/pages/gov/initiative_serializer.py
from main.pages.gov.initiative import InitiativePage
from rest_framework import serializers
from main.pages.base_serializer import BasePageSerializer
from main.pages.gov.numbering import build_reference


class InitiativePageSerializer(BasePageSerializer):
    reference = serializers.SerializerMethodField()

    def get_reference(self, obj):
        return build_reference(obj)

    class Meta(BasePageSerializer.Meta):
        model = InitiativePage
        fields = BasePageSerializer.Meta.fields + [
            "summary", "body", "status", "priority", "sequence", "number", "reference",
        ]