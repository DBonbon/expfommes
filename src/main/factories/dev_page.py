from .base_page import BasePageFactory
from ..pages. import DevPage


class DevPageFactory(BasePageFactory):
    class Meta:
        model = DevPage
