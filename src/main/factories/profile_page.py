from .base_page import BasePageFactory
from ..pages. import ProfilePage


class ProfilePageFactory(BasePageFactory):
    class Meta:
        model = ProfilePage
