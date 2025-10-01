from main.pages.article_index import ArticleIndexPage
from main.pages.article import ArticlePage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.models import Page

class ArticleSerializer(serializers.ModelSerializer):
    """ Serializer for article pages """
    author = serializers.CharField(source='get_parent.title', read_only=True)
    first_image = serializers.SerializerMethodField()
    intro = serializers.SerializerMethodField()
   
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url', 'author', 'first_image', 'intro']
   
    def get_intro(self, obj):
        """Get the intro text from the article"""
        article = obj.specific
        if hasattr(article, 'intro') and article.intro:
            return article.intro
        return None
   
    def get_first_image(self, obj):
        """Use the ArticlePage's get_first_image method"""
        article = obj.specific
        if hasattr(article, 'get_first_image'):
            return article.get_first_image()
        return None

class ArticleIndexPageSerializer(BasePageSerializer):
    articles = serializers.SerializerMethodField()
    subtitle = serializers.SerializerMethodField()
   
    class Meta:
        model = ArticleIndexPage
        fields = BasePageSerializer.Meta.fields + ['intro', 'articles', 'subtitle']
   
    def get_subtitle(self, obj):
        """ Generate a subtitle based on article count in current locale """
        article_count = ArticlePage.objects.live().filter(locale=obj.locale).count()
        return f"Explore {article_count} articles from our authors"
   
    def get_articles(self, obj):
        """ Returns articles filtered by the current locale """
        articles = ArticlePage.objects.live().filter(locale=obj.locale).specific()
        return ArticleSerializer(articles, many=True, context=self.context).data