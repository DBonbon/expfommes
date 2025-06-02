from . import PasswordResetConfirmPage
from ..base_serializer import BasePageSerializer


class PasswordResetConfirmPageSerializer(BasePageSerializer):
    class Meta:
        model = PasswordResetConfirmPage
        fields = BasePageSerializer.Meta.fields

