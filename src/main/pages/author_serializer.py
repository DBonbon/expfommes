from . import AuthorPage
from .base_serializer import BasePageSerializer


class AuthorPageSerializer(BasePageSerializer):
    class Meta:
        model = AuthorPage
        fields = BasePageSerializer.Meta.fields

