# src/main/factories/concept_page.py
from .base_page import BasePageFactory
from ..pages. import conceptPage


class conceptPageFactory(BasePageFactory):
    class Meta:
        model = conceptPage
