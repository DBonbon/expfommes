from main.pages.tool import ToolPage

from . import UtilityPage
from .base_serializer import BasePageSerializer


class UtilityPageSerializer(BasePageSerializer):
    
    class Meta:
        model = UtilityPage
        fields = [
                     "text",
                 ] + BasePageSerializer.Meta.fields 

