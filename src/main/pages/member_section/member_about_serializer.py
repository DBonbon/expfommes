from main.pages.member_section.member_about import MemberAboutPage
from main.pages.base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.images.api.fields import ImageRenditionField
from wagtail.rich_text import expand_db_html

class MemberAboutPageSerializer(BasePageSerializer):

    class Meta:
        model = MemberAboutPage
        fields = BasePageSerializer.Meta.fields + [
            "intro",
            "body",
        ]