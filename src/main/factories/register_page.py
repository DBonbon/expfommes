# src/main/factories/register_page.py
from .base_page import BasePageFactory
from ..pages. import RegisterPage


class RegisterPageFactory(BasePageFactory):
    class Meta:
        model = RegisterPage
