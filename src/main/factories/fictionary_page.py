# src/main/factories/fictionary_page.py
from .base_page import BasePageFactory
from ..pages import FictionaryPage


class FictionaryPageFactory(BasePageFactory):
    class Meta:
        model = FictionaryPage
