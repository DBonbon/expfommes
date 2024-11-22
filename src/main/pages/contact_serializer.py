from . import ContactPage
from .base_serializer import BasePageSerializer


class ContactPageSerializer(BasePageSerializer):
    class Meta:
        model = ContactPage
        fields = BasePageSerializer.Meta.fields

