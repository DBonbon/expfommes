# /src/main/pages/section/section_landing_serializer.py
from main.pages.section.section_landing import SectionLandingPage
from main.pages.base_serializer import BasePageSerializer
from wagtail.models import Page
from rest_framework import serializers

class ChildPageSerializer(serializers.ModelSerializer):
    """ Serializer for child pages """
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url']

class SectionLandingPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()

    class Meta:
        model = SectionLandingPage
        fields = BasePageSerializer.Meta.fields + [
            'intro',
            'body',
            'children',
        ]

    def get_children(self, obj):
        children = obj.get_children().live().in_menu()
        return ChildPageSerializer(children, many=True).data