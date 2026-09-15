# src/main/factories/section_landing_page.py
from .base_page import BasePageFactory
from ..pages. import section_landingPage


class section_landingPageFactory(BasePageFactory):
    class Meta:
        model = section_landingPage
