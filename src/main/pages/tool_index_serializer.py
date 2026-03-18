# src/main/pages/home_serializer.py
from .tool_index import ToolIndexPage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.models import Page
from wagtail.rich_text import expand_db_html
from wagtail.images.api.fields import ImageRenditionField

# In home_serializer.py (or wherever ChildPageSerializer lives)

class ChildPageSerializer(serializers.ModelSerializer):
    first_image = serializers.SerializerMethodField()
    intro = serializers.SerializerMethodField()
    meta = serializers.SerializerMethodField()       # ADD THIS

    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url', 'first_image', 'intro', 'meta']

    def get_meta(self, obj):
        """Extract meta StreamField values from the specific page"""
        specific = obj.specific
        meta_stream = getattr(specific, 'meta', None)
        if not meta_stream:
            return {}
        # meta is a StreamField with a single 'meta' block type
        for block in meta_stream:
            if block.block_type == 'meta':
                value = block.value
                return {
                    'start_date': str(value.get('start_date')) if value.get('start_date') else None,
                    'release_date': str(value.get('release_date')) if value.get('release_date') else None,
                    'technologies': list(value.get('technologies', [])),
                    'status': value.get('status'),
                    'developers': list(value.get('developers', [])),
                    'project_type': value.get('project_type'),
                    'version': value.get('version'),
                }
        return {}

    def get_intro(self, obj):
        specific = obj.specific
        if hasattr(specific, 'intro') and specific.intro:
            return specific.intro
        return None

    def get_first_image(self, obj):
        specific = obj.specific
        image = specific.get_first_image() if hasattr(specific, 'get_first_image') else None
        if image:
            return {
                'url': image.file.url,
                'alt': getattr(image, 'alt', ''),
                'title': getattr(image, 'title', ''),
                'width': image.width,
                'height': image.height,
            }
        return None
    
class ToolIndexPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()
    
    class Meta:
        model = ToolIndexPage
        fields = BasePageSerializer.Meta.fields + [
            'intro',
            'description',
            'children',  # Add 'children' to fields
        ]

    def get_children(self, obj):
        """ Returns the child pages of the Tool index page, including first_image """
        children = obj.get_children().live().in_menu()
        return ChildPageSerializer(children, many=True).data
