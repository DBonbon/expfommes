from main.pages.knowledge_section.knowledge_about import KnowledgeAboutPage
from main.pages.base_serializer import BasePageSerializer


class KnowledgeAboutPageSerializer(BasePageSerializer):
    class Meta:
        model = KnowledgeAboutPage
        fields = BasePageSerializer.Meta.fields
