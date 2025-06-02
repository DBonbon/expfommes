from .base_page import BasePageFactory
from ..pages. import PasswordResetConfirmPage


class PasswordResetConfirmPageFactory(BasePageFactory):
    class Meta:
        model = PasswordResetConfirmPage
