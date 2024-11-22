from . import AboutPage
from .base_serializer import BasePageSerializer


class AboutPageSerializer(BasePageSerializer):
    class Meta:
        model = AboutPage
        fields = BasePageSerializer.Meta.fields

