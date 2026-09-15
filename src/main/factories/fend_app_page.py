# src/main/factories/fend_app_page.py
from .base_page import BasePageFactory
from ..pages. import FendAppPage


class FendAppPageFactory(BasePageFactory):
    class Meta:
        model = FendAppPage
