# src/main/factories/_page.py
from wagtail_factories import PageFactory
from ..pages.article import ArticlePage
from ..pages.member import MemberPage
from ..pages.members_index import MembersIndexPage
from ..pages.fictionary import FictionaryPage
from ..pages.fictionary_index import FictionaryIndexPage
from .base_page import BasePageFactory

class ArticlePageFactory(BasePageFactory):
    class Meta:
        model = ArticlePage

class MemberPageFactory(BasePageFactory):
    class Meta:
        model = MemberPage

class MembersIndexPageFactory(BasePageFactory):
    class Meta:
        model = MembersIndexPage

class FictionaryPageFactory(BasePageFactory):
    class Meta:
        model = FictionaryPage

class FictionaryIndexPageFactory(BasePageFactory):
    class Meta:
        model = FictionaryIndexPage
