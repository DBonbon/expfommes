from . import CategoriesPage
from .base_serializer import BasePageSerializer


class CategoriesPageSerializer(BasePageSerializer):
    class Meta:
        model = CategoriesPage
        fields = BasePageSerializer.Meta.fields

