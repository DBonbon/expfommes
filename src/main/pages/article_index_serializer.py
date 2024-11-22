from . import ArticleIndexPage
from .base_serializer import BasePageSerializer


class ArticleIndexPageSerializer(BasePageSerializer):
    class Meta:
        model = ArticleIndexPage
        fields = BasePageSerializer.Meta.fields

