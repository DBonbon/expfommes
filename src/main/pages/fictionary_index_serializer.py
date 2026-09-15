# src/main/pages/fictionary_index_serializer.py
# src/main/pages/home_serializer.py
from . import FictionaryIndexPage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.models import Page
from wagtail.rich_text import expand_db_html
from wagtail.images.api.fields import ImageRenditionField

class ChildPageSerializer(serializers.ModelSerializer):
    """ Serializer for child pages """
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url']  # Add any other fields you need

class FictionaryIndexPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()
    
    class Meta:
        model = FictionaryIndexPage
        fields = BasePageSerializer.Meta.fields + [
            'intro',
            'body',
            'children',  # Add 'children' to fields
        ]

    def get_children(self, obj):
        """ Returns the child pages of the fictionary index page """
        children = obj.get_children().live().in_menu()  # Get only live pages that are in the menu
        return ChildPageSerializer(children, many=True).data
