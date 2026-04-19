from . import ToolPage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.models import Page
from wagtail.rich_text import expand_db_html
from main.taxonomy_serializers import TaxonomyItemSerializer

class ChildPageSerializer(serializers.ModelSerializer):
    """ Serializer for child pages """
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url', 'taxonomy',]  # Add any other fields you need

class ToolPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()
    taxonomy = serializers.SerializerMethodField()

    class Meta:
        model = ToolPage
        fields = [
                     "intro", "body", "meta", "children",
                 ] + BasePageSerializer.Meta.fields

    def get_children(self, obj):
        """ Returns the child pages of the authors page """
        children = obj.get_children().live().in_menu()  # Get only live pages that are in the menu
        return ChildPageSerializer(children, many=True).data
    
    def get_taxonomy(self, obj):
        return TaxonomyItemSerializer(
            obj.taxonomy.select_related('group').all(),
            many=True
        ).data
   

