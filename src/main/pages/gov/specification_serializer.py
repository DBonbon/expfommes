# main/pages/gov/specification_serializer.py
from main.pages.gov.specification import SpecificationPage
from main.pages.base_serializer import BasePageSerializer


class SpecificationPageSerializer(BasePageSerializer):
    class Meta(BasePageSerializer.Meta):
        model = SpecificationPage
        fields = BasePageSerializer.Meta.fields + [
            "summary", "body", "status", "priority",
        ]