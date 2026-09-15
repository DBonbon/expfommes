# src/main/factories/password_reset_page.py
from .base_page import BasePageFactory
from ..pages. import PasswordResetPage


class PasswordResetPageFactory(BasePageFactory):
    class Meta:
        model = PasswordResetPage
