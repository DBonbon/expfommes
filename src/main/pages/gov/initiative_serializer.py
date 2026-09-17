# main/pages/gov/initiative_serializer.py
from main.pages.gov.initiative import InitiativePage
from main.pages.base_serializer import BasePageSerializer


class InitiativePageSerializer(BasePageSerializer):
    class Meta(BasePageSerializer.Meta):
        model = InitiativePage
        fields = BasePageSerializer.Meta.fields + [
            "summary", "body", "status", "priority", "sequence",
        ]