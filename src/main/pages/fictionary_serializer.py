from . import FictionaryPage
from .base_serializer import BasePageSerializer


class FictionaryPageSerializer(BasePageSerializer):
    class Meta:
        model = FictionaryPage
        fields = BasePageSerializer.Meta.fields

