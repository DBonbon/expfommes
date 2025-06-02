from .base_page import BasePageFactory
from ..pages. import DirectoryPage


class DirectoryPageFactory(BasePageFactory):
    class Meta:
        model = DirectoryPage
