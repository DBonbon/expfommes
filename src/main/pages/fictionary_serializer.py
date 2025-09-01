from . import FictionaryPage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.rich_text import expand_db_html

class FictionaryPageSerializer(BasePageSerializer):
    #children = serializers.SerializerMethodField()
    class Meta:
        model = FictionaryPage
        fields = BasePageSerializer.Meta.fields + ['body',]

