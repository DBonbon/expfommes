# main/pages/gov/specification_serializer.py
from main.pages.gov.specification import SpecificationPage
from rest_framework import serializers
from main.pages.base_serializer import BasePageSerializer
from main.pages.gov.numbering import build_reference


class SpecificationPageSerializer(BasePageSerializer):
    reference = serializers.SerializerMethodField()

    def get_reference(self, obj):
        return build_reference(obj)

    class Meta(BasePageSerializer.Meta):
        model = SpecificationPage
        fields = BasePageSerializer.Meta.fields + [
            "summary", "body", "status", "priority", "number", "reference",
        ]