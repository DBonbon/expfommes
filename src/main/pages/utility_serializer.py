from . import UtilityPage
from .base_serializer import BasePageSerializer


class UtilityPageSerializer(BasePageSerializer):
    class Meta:
        model = UtilityPage
        fields = BasePageSerializer.Meta.fields 

