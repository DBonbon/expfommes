from .base_page import BasePageFactory
from ..pages. import EmailVerificationPage


class EmailVerificationPageFactory(BasePageFactory):
    class Meta:
        model = EmailVerificationPage
