# src/main/pages/auth/password_reset_serializer.py
from . import PasswordResetPage
from ..base_serializer import BasePageSerializer


class PasswordResetPageSerializer(BasePageSerializer):
    class Meta:
        model = PasswordResetPage
        fields = BasePageSerializer.Meta.fields

