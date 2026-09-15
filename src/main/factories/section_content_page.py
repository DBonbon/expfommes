# src/main/factories/section_content_page.py
from .base_page import BasePageFactory
from ..pages. import section_contentPage


class section_contentPageFactory(BasePageFactory):
    class Meta:
        model = section_contentPage
