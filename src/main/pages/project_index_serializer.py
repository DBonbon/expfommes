# src/main/pages/home_serializer.py
from . import ProjectIndexPage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.models import Page
from wagtail.rich_text import expand_db_html
from wagtail.images.api.fields import ImageRenditionField

class ChildPageSerializer(serializers.ModelSerializer):
    first_image = serializers.SerializerMethodField()

    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url', 'first_image']

    def get_first_image(self, obj):
        Project = obj.specific
        image = Project.get_first_image() if hasattr(Project, 'get_first_image') else None
        if image:
            return {
                'url': image.file.url,
                'alt': getattr(image, 'alt', ''),
                'title': getattr(image, 'title', ''),
                'width': image.width,
                'height': image.height
            }
        return None

class ProjectIndexPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()
    
    class Meta:
        model = ProjectIndexPage
        fields = BasePageSerializer.Meta.fields + [
            'intro',
            'children',  # Add 'children' to fields
        ]

    def get_children(self, obj):
        """ Returns the child pages of the Project index page, including first_image """
        children = obj.get_children().live().in_menu()
        return ChildPageSerializer(children, many=True).data
