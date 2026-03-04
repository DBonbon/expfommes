from main.pages.knwoledge_section.knowledge_hub import KnowledgeHubPage
from main.pages.base_serializer import BasePageSerializer


class KnowledgeHubPageSerializer(BasePageSerializer):
    class Meta:
        model = KnowledgeHubPage
        fields = BasePageSerializer.Meta.fields
