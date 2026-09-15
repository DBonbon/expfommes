# src/main/factories/policy_page.py
from .base_page import BasePageFactory
from ..pages. import rulePage


class rulePageFactory(BasePageFactory):
    class Meta:
        model = rulePage
