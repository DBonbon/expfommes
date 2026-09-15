# src/main/factories/password_reset_confirm_page.py
from .base_page import BasePageFactory
from ..pages. import PasswordResetConfirmPage


class PasswordResetConfirmPageFactory(BasePageFactory):
    class Meta:
        model = PasswordResetConfirmPage
