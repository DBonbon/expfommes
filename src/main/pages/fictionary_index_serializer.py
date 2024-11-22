from . import FictionaryIndexPage
from .base_serializer import BasePageSerializer


class FictionaryIndexPageSerializer(BasePageSerializer):
    class Meta:
        model = FictionaryIndexPage
        fields = BasePageSerializer.Meta.fields

