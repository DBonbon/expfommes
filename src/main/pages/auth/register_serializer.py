from . import RegisterPage
from ..base_serializer import BasePageSerializer


class RegisterPageSerializer(BasePageSerializer):
    class Meta:
        model = RegisterPage
        fields = BasePageSerializer.Meta.fields

