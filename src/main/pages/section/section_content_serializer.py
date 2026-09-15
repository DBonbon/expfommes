# src/main/pages/section/section_content_serializer.py
from main.pages.section.section_content import SectionContentPage
from main.pages.base_serializer import BasePageSerializer
from wagtail.models import Page
from rest_framework import serializers
from main.serializers import FootnotesSerializerMixin


class ChildPageSerializer(serializers.ModelSerializer):
    """ Serializer for child pages """
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url']


class SectionContentPageSerializer(FootnotesSerializerMixin, BasePageSerializer):
    children = serializers.SerializerMethodField()
    topics = serializers.SerializerMethodField()

    class Meta:
        model = SectionContentPage
        fields = BasePageSerializer.Meta.fields + [
            'intro',
            'body',
            'children',
            'topics',
            'footnotes',
        ]

    def get_children(self, obj):
        children = obj.get_children().live().in_menu()
        return ChildPageSerializer(children, many=True).data

    def get_topics(self, obj):
        return [
            {'id': t.id, 'title': t.title, 'url': t.get_url(), 'topic_type': t.topic_type}
            for t in obj.topics.filter(live=True)
        ]