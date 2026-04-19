from . import ToolPage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.models import Page
from main.taxonomy_serializers import TaxonomyItemSerializer

class ChildPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url']  # taxonomy removed

class ToolPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()
    taxonomy = serializers.SerializerMethodField()

    class Meta:
        model = ToolPage
        fields = [
            "intro", "body", "meta", "children", "taxonomy",  # taxonomy added
        ] + BasePageSerializer.Meta.fields

    def get_children(self, obj):
        children = obj.get_children().live().in_menu()
        return ChildPageSerializer(children, many=True).data

    def get_taxonomy(self, obj):
        return TaxonomyItemSerializer(
            obj.taxonomy.select_related('group').all(),
            many=True
        ).data