# src/main/pages/auth/profile_serializer.py
from . import ProfilePage
from ..base_serializer import BasePageSerializer


class ProfilePageSerializer(BasePageSerializer):
    class Meta:
        model = ProfilePage
        fields = BasePageSerializer.Meta.fields

