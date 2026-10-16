# src/main/factories/member_page.py
from .base_page import BasePageFactory
from ..pages import MemberPage


class MemberPageFactory(BasePageFactory):
    class Meta:
        model = MemberPage
