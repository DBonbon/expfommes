# /src/main/pages/section/section_index_serializer.py
from main.pages.section.section_index import SectionIndexPage
from main.pages.base_serializer import BasePageSerializer
from wagtail.models import Page
from rest_framework import serializers


class ChildPageSerializer(serializers.ModelSerializer):
    first_image = serializers.SerializerMethodField()
    intro = serializers.SerializerMethodField()
    meta = serializers.SerializerMethodField()
    page_type = serializers.SerializerMethodField()

    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url', 'first_image', 'intro', 'meta', 'page_type']

    def get_page_type(self, obj):
        return obj.specific_class.__name__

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

    def get_meta(self, obj):
        specific = obj.specific
        meta_stream = getattr(specific, 'meta', None)
        if not meta_stream:
            return {}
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


class SectionIndexPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()

    class Meta:
        model = SectionIndexPage
        fields = BasePageSerializer.Meta.fields + [
            'intro',
            'children',
        ]

    def get_children(self, obj):
        parent = obj.get_parent()
        if not parent:
            return []
        siblings = parent.get_children().live().in_menu().exclude(id=obj.id)
        return ChildPageSerializer(siblings, many=True).data