# src/main/factories/gov_uni_index_page.py
from .base_page import BasePageFactory
from ..pages. import gov_uni_indexPage


class gov_uni_indexPageFactory(BasePageFactory):
    class Meta:
        model = gov_uni_indexPage
