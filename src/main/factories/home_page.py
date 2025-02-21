from wagtail_factories import PageFactory

from ..pageshome import HomePage


class HomePageFactory(PageFactory):
    class Meta:
        model = HomePage
