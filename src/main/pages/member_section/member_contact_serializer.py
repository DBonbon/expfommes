from main.pages.member_section.member_contact import MemberContactPage
from main.pages.base_serializer import BasePageSerializer


class MemberContactPageSerializer(BasePageSerializer):
    class Meta:
        model = MemberContactPage
        fields = BasePageSerializer.Meta.fields