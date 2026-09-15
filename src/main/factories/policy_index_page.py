# src/main/factories/policy_index_page.py
from .base_page import BasePageFactory
from ..pages. import rule_indexPage


class rule_indexPageFactory(BasePageFactory):
    class Meta:
        model = rule_indexPage
