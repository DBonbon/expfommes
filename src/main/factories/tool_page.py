# src/main/factories/tool_page.py
from .base_page import BasePageFactory
from ..pages. import toolPage


class toolPageFactory(BasePageFactory):
    class Meta:
        model = toolPage
