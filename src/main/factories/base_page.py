from wagtail_factories import PageFactory

from ..pagesbase import BasePage


class BasePageFactory(PageFactory):
    class Meta:
        model = BasePage
