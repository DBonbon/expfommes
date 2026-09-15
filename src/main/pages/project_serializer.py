# src/main/pages/project_serializer.py
# /src/main/pages/project_serializer.py
from . import ProjectPage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.models import Page
from wagtail.rich_text import expand_db_html

class ChildPageSerializer(serializers.ModelSerializer):
    """ Serializer for child pages """
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url']  # Add any other fields you need

class ProjectPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()
    topics = serializers.SerializerMethodField()

    class Meta:
        model = ProjectPage
        fields = [
                     "intro", "body", "meta", "children", "topics",
                 ] + BasePageSerializer.Meta.fields

    def get_children(self, obj):
        """ Returns the child pages of the authors page """
        children = obj.get_children().live().in_menu()  # Get only live pages that are in the menu
        return ChildPageSerializer(children, many=True).data

    def get_topics(self, obj):
        return [
            {'id': t.id, 'title': t.title, 'url': t.get_url(), 'topic_type': t.topic_type}
            for t in obj.topics.filter(live=True)
        ]

