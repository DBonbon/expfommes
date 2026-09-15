# src/main/factories/_page.py
from wagtail_factories import PageFactory
from ..pages.article import ArticlePage
from ..pages.author import AuthorPage
from ..pages.authors import AuthorsPage
from ..pages.fictionary import FictionaryPage
from ..pages.fictionary_index import FictionaryIndexPage
from .base_page import BasePageFactory

class ArticlePageFactory(BasePageFactory):
    class Meta:
        model = ArticlePage

class AuthorPageFactory(BasePageFactory):
    class Meta:
        model = AuthorPage

class AuthorsPageFactory(BasePageFactory):
    class Meta:
        model = AuthorsPage

class FictionaryPageFactory(BasePageFactory):
    class Meta:
        model = FictionaryPage

class FictionaryIndexPageFactory(BasePageFactory):
    class Meta:
        model = FictionaryIndexPage
