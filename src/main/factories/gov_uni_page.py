from .base_page import BasePageFactory
from ..pages. import gov_uniPage


class gov_uniPageFactory(BasePageFactory):
    class Meta:
        model = gov_uniPage
