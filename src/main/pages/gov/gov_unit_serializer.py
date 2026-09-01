from main.pages.gov.gov_unit import GovUnitPage
from main.pages.base_serializer import BasePageSerializer


class GovUnitPageSerializer(BasePageSerializer):
    class Meta:
        model = GovUnitPage
        fields = [
            "code",
            "intro",
            "body",
            "draft",
        ] + BasePageSerializer.Meta.fields