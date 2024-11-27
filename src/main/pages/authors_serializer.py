from . import AuthorsPage
from .base_serializer import BasePageSerializer


class AuthorsPageSerializer(BasePageSerializer):
    class Meta:
        model = AuthorsPage
        fields = BasePageSerializer.Meta.fields

