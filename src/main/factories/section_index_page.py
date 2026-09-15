# src/main/factories/section_index_page.py
from .base_page import BasePageFactory
from ..pages. import section_indexPage


class section_indexPageFactory(BasePageFactory):
    class Meta:
        model = section_indexPage
