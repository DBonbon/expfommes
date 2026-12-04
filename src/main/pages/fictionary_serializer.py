# src/main/pages/fictionary_serializer.py
from . import FictionaryPage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.rich_text import expand_db_html

class FictionaryPageSerializer(BasePageSerializer):
    #children = serializers.SerializerMethodField()
    topics = serializers.SerializerMethodField()
    class Meta:
        model = FictionaryPage
        fields = BasePageSerializer.Meta.fields + ['body', 'topics']

    def get_topics(self, obj):
        return [
            {'id': t.id, 'title': t.title, 'url': t.get_url(), 'topic_type': t.topic_type}
            for t in obj.topics.filter(live=True)
        ]
