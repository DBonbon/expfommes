# src/main/factories/domain_page.py
from .base_page import BasePageFactory
from ..pages. import domainPage


class domainPageFactory(BasePageFactory):
    class Meta:
        model = domainPage
