# src/main/pages/tool_serializer.py
from . import ToolPage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.models import Page

class ChildPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url']

class ToolPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()
    topics = serializers.SerializerMethodField()

    class Meta:
        model = ToolPage
        fields = [
            "topics",
            "children",
        ] + BasePageSerializer.Meta.fields

    def get_children(self, obj):
        children = obj.get_children().live().in_menu()
        return ChildPageSerializer(children, many=True).data


    def get_topics(self, obj):
        return [
            {'id': t.id, 'title': t.title, 'url': t.get_url(), 'topic_type': t.topic_type}
            for t in obj.topics.filter(live=True)
        ]