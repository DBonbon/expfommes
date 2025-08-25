from .base_page import BasePageFactory
from ..pages. import PlatformPage


class PlatformPageFactory(BasePageFactory):
    class Meta:
        model = PlatformPage
