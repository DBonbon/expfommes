# src/main/factories/login_page.py
from .base_page import BasePageFactory
from ..pages. import LoginPage


class LoginPageFactory(BasePageFactory):
    class Meta:
        model = LoginPage
