# src/main/pages/fend_app_serializer.py
from . import FendAppPage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.models import Page
from wagtail.rich_text import expand_db_html
from wagtail.images.api.fields import ImageRenditionField

class ChildPageSerializer(serializers.ModelSerializer):
    """ Serializer for child pages """
    class Meta:
        model = Page
  
class FendAppPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()
    topics = serializers.SerializerMethodField()
    
    class Meta:
        model = FendAppPage
        fields = BasePageSerializer.Meta.fields + [
            'body',
            'children',  # Add 'children' to fields
            'topics',  # Add 'topics' to fields
        ]

    def get_children(self, obj):
        """ Returns the child pages of the dev index page, including first_image """
        children = obj.get_children().live().in_menu()
        return ChildPageSerializer(children, many=True).data
    
    def get_topics(self, obj):
        return [
            {'id': t.id, 'title': t.title, 'url': t.get_url(), 'topic_type': t.topic_type}
            for t in obj.topics.filter(live=True)
        ]
