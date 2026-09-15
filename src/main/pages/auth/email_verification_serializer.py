# src/main/pages/auth/email_verification_serializer.py
from . import EmailVerificationPage
from ..base_serializer import BasePageSerializer


class EmailVerificationPageSerializer(BasePageSerializer):
    class Meta:
        model = EmailVerificationPage
        fields = BasePageSerializer.Meta.fields

