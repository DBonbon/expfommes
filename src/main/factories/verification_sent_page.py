# src/main/factories/verification_sent_page.py
from .base_page import BasePageFactory
from ..pages. import VerificationSentPage


class VerificationSentPageFactory(BasePageFactory):
    class Meta:
        model = VerificationSentPage
