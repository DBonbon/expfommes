# src/main/factories/decision_page.py
from .base_page import BasePageFactory
from ..pages. import decisionPage


class decisionPageFactory(BasePageFactory):
    class Meta:
        model = decisionPage
