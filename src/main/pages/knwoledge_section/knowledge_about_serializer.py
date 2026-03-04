from main.pages.knwoledge_section.knowledge_about import KnowledgeAboutPage
from main.pages.base_serializer import BasePageSerializer


class KnowledgeAboutPageSerializer(BasePageSerializer):
    class Meta:
        model = KnowledgeAboutPage
        fields = BasePageSerializer.Meta.fields
