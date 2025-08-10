from rest_framework import serializers
from wagtail.rich_text import expand_db_html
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
    first_image = serializers.SerializerMethodField()  # Add first image field
    
    class Meta:
        model = ArticlePage
        fields = BasePageSerializer.Meta.fields + [
            "intro",
            "body",
            "children",
            "tags",
            "categories",
            "footnotes",
            "first_image",  # Add to fields
        ]
    
    def get_first_image(self, obj):
        """Extract the first image from the article's StreamField body"""
        for block in obj.body:
            # Check image_text block
            if block.block_type == 'image_text':
                image = block.value.get('image')
                if image:
                    return {
                        'url': image.file.url,
                        'alt': getattr(image, 'alt', ''),
                        'title': getattr(image, 'title', ''),
                        'width': image.width,
                        'height': image.height
                    }
            
            # Check image_carousel block (first image in list)
            elif block.block_type == 'image_carousel':
                if block.value and len(block.value) > 0:
                    image = block.value[0]  # First image in carousel
                    if image:
                        return {
                            'url': image.file.url,
                            'alt': getattr(image, 'alt', ''),
                            'title': getattr(image, 'title', ''),
                            'width': image.width,
                            'height': image.height
                        }
            
            # Check thumbnail_gallery block (first image in list)
            elif block.block_type == 'thumbnail_gallery':
                if block.value and len(block.value) > 0:
                    image = block.value[0]  # First image in gallery
                    if image:
                        return {
                            'url': image.file.url,
                            'alt': getattr(image, 'alt', ''),
                            'title': getattr(image, 'title', ''),
                            'width': image.width,
                            'height': image.height
                        }
            
            # Check feature_block
            elif block.block_type == 'feature_block':
                image = block.value.get('image')
                if image:
                    return {
                        'url': image.file.url,
                        'alt': getattr(image, 'alt', ''),
                        'title': getattr(image, 'title', ''),
                        'width': image.width,
                        'height': image.height
                    }
        
        return None  # No image found - frontend can use background color
    
    def get_children(self, obj):
        """ Returns the child pages of the article page """
        children = obj.get_children().live().in_menu()
        return ChildPageSerializer(children, many=True).data
    
    def get_footnotes(self, obj):
        """ Returns the footnotes associated with the article page """
        footnotes = obj.footnotes.all()
        return FootnoteSerializer(footnotes, many=True).data