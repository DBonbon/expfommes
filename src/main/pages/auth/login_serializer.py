from . import LoginPage
from ..base_serializer import BasePageSerializer


class LoginPageSerializer(BasePageSerializer):
    class Meta:
        model = LoginPage
        fields = BasePageSerializer.Meta.fields

