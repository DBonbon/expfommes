# main/pages/gov/specification_index_serializer.py
from main.pages.base_serializer import BasePageSerializer
from main.pages.gov.specification_index import SpecificationIndexPage


class SpecificationIndexPageSerializer(BasePageSerializer):
    class Meta(BasePageSerializer.Meta):
        model = SpecificationIndexPage
        fields = BasePageSerializer.Meta.fields