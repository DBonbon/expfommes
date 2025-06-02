from . import AboutPage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.models import Page
from wagtail.rich_text import expand_db_html
from wagtail.images.api.fields import ImageRenditionField

class ChildPageSerializer(serializers.ModelSerializer):
    """ Serializer for child pages """
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url']  # Add any other fields you need

class AboutPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()
    image = ImageRenditionField("max-1000x800")
    #intro = serializers.SerializerMethodField()

    class Meta:
        model = AboutPage
        fields = [
                     "intro", "company_name", "image", "children",
                 ] + BasePageSerializer.Meta.fields

    def get_children(self, obj):
        """ Returns the child pages of the authors page """
        children = obj.get_children().live().in_menu()  # Get only live pages that are in the menu
        return ChildPageSerializer(children, many=True).data
