# src/main/pages/gov/gov_landing_serializer.py
from rest_framework import serializers
from wagtail.models import Page

from main.pages.base_serializer import BasePageSerializer
from main.pages.gov.gov_landing import GovLandingPage


class ChildPageSerializer(serializers.ModelSerializer):
    """Serializer for child pages"""
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url']


class GovLandingPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()

    class Meta:
        model = GovLandingPage
        fields = BasePageSerializer.Meta.fields + [
            'intro',
            'body',
            'children',
        ]

    def get_children(self, obj):
        children = obj.get_children().live().in_menu()
        return ChildPageSerializer(children, many=True).data
