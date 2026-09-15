# src/main/pages/auth/password_reset_confirm_serializer.py
from . import PasswordResetConfirmPage
from ..base_serializer import BasePageSerializer


class PasswordResetConfirmPageSerializer(BasePageSerializer):
    class Meta:
        model = PasswordResetConfirmPage
        fields = BasePageSerializer.Meta.fields

