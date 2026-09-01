from main.pages.gov.decision_index import DecisionIndexPage
from main.pages.base_serializer import BasePageSerializer


class DecisionIndexPageSerializer(BasePageSerializer):
    class Meta:
        model = DecisionIndexPage
        fields = BasePageSerializer.Meta.fields