from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from rest_framework import serializers
from wagtail.models import Page
from wagtail.rich_text import expand_db_html

from .base import BasePage

class ChildPageSerializer(serializers.ModelSerializer):
    """ Serializer for child pages """
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url']  # Add any other fields you need

class FictionaryIndexPage(HeadlessPreviewMixin, BasePage):
    parent_page_types = ['HomePage']
    subpage_types = ['FictionaryPage']

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.FictionaryIndexPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("FictionaryIndex")

    def get_children(self, obj):
        """ Returns the child pages of the authors page """
        children = obj.get_children().live().in_menu()  # Get only live pages that are in the menu
        return ChildPageSerializer(children, many=True).data
