from .base_page import BasePageFactory
from ..pages import specificationPage


class specificationPageFactory(BasePageFactory):
    class Meta:
        model = specificationPage
