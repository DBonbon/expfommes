# src/main/pages/auth/register_serializer.py
from . import RegisterPage
from ..base_serializer import BasePageSerializer


class RegisterPageSerializer(BasePageSerializer):
    class Meta:
        model = RegisterPage
        fields = BasePageSerializer.Meta.fields

