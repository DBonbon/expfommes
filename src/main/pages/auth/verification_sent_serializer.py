# src/main/pages/auth/verification_sent_serializer.py
from . import VerificationSentPage
from ..base_serializer import BasePageSerializer


class VerificationSentPageSerializer(BasePageSerializer):
    class Meta:
        model = VerificationSentPage
        fields = BasePageSerializer.Meta.fields

