# src/main/factories/article_page.py
from .base_page import BasePageFactory
from ..pages import ArticlePage


class ArticlePageFactory(BasePageFactory):
    class Meta:
        model = ArticlePage
