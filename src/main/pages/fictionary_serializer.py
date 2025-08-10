from . import FictionaryPage
from .base_serializer import BasePageSerializer
from rest_framework import serializers


class FictionaryPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()
    class Meta:
        model = FictionaryPage
        fields = BasePageSerializer.Meta.fields + ['children']

