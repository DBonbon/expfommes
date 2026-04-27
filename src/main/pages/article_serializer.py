from rest_framework import serializers
from fields.fields import TagField, CategoryField
from .base_serializer import BasePageSerializer
from . import ArticlePage
from wagtail.models import Page
from wagtail_footnotes.models import Footnote
from wagtail.rich_text import expand_db_html

class FootnoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Footnote
        fields = ["uuid", "text", "id"]

class ChildPageSerializer(serializers.ModelSerializer):
    """ Serializer for child pages """
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url']

class ArticlePageSerializer(BasePageSerializer):
    tags = TagField()
    categories = CategoryField()
    children = serializers.SerializerMethodField()
    footnotes = serializers.SerializerMethodField()
    first_image = serializers.SerializerMethodField()
    topics = serializers.SerializerMethodField()
    
    class Meta:
        model = ArticlePage
        fields = BasePageSerializer.Meta.fields + [
            "intro",
            "body",
            "children",
            "tags",
            "categories",
            "topics",
            "footnotes",
            "first_image",
        ]
    
    def get_first_image(self, obj):
        """Use the ArticlePage's get_first_image method"""
        return obj.get_first_image()
    
    def get_children(self, obj):
        """ Returns the child pages of the article page """
        children = obj.get_children().live().in_menu()
        return ChildPageSerializer(children, many=True).data
    
    def get_footnotes(self, obj):
        """ Returns the footnotes associated with the article page """
        footnotes = obj.footnotes.all()
        return FootnoteSerializer(footnotes, many=True).data
    
    def get_topics(self, obj):
        return [
            {'id': t.id, 'title': t.title, 'url': t.get_url(), 'topic_type': t.topic_type}
            for t in obj.topics.filter(live=True)
        ]