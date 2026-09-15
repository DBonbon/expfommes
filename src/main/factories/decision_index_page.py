# src/main/factories/decision_index_page.py
from .base_page import BasePageFactory
from ..pages. import decision_indexPage


class decision_indexPageFactory(BasePageFactory):
    class Meta:
        model = decision_indexPage
