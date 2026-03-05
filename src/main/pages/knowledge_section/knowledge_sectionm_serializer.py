from main.pages.knowledge_section.knowledge_sectionm import KnowledgeSectionmPage
from main.pages.base_serializer import BasePageSerializer


class KnowledgeSectionmPageSerializer(BasePageSerializer):
    class Meta:
        model = KnowledgeSectionmPage
        fields = BasePageSerializer.Meta.fields
