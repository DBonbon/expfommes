# src/main/factories/members_index_page.py
from .base_page import BasePageFactory
from ..pages import MembersIndexPage


class MembersIndexPageFactory(BasePageFactory):
    class Meta:
        model = MembersIndexPage
