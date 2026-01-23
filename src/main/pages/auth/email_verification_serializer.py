from . import EmailVerificationPage
from ..base_serializer import BasePageSerializer


class EmailVerificationPageSerializer(BasePageSerializer):
    class Meta:
        model = EmailVerificationPage
        fields = BasePageSerializer.Meta.fields

