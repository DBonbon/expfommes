from main.pages.knowledge_section.knowledge_article_index import KnowledgeArticleIndexPage
from main.pages.base_serializer import BasePageSerializer


class KnowledgeArticleIndexPageSerializer(BasePageSerializer):
    class Meta:
        model = KnowledgeArticleIndexPage
        fields = BasePageSerializer.Meta.fields
