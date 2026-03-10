from main.pages{{ module_path }}.{{ file_name }} import {{ name }}Page
from main.pages.base_serializer import BasePageSerializer


class {{ name }}PageSerializer(BasePageSerializer):
    class Meta:
        model = {{ name }}Page
        fields = BasePageSerializer.Meta.fields