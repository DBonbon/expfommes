from main.pages.knowledge_section.knowledge_article_index import KnowledgeArticleIndexPage
from main.pages.article import ArticlePage
from main.pages.base_serializer import BasePageSerializer
from wagtail.models import Page
from rest_framework import serializers


class ArticleSerializer(serializers.ModelSerializer):
    """Serializer for article pages"""
    author = serializers.CharField(source='get_parent.title', read_only=True)
    first_image = serializers.SerializerMethodField()
    intro = serializers.SerializerMethodField()

    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url', 'author', 'first_image', 'intro']

    def get_intro(self, obj):
        article = obj.specific
        if hasattr(article, 'intro') and article.intro:
            return article.intro
        return None

    def get_first_image(self, obj):
        article = obj.specific
        if hasattr(article, 'get_first_image'):
            return article.get_first_image()
        return None


class KnowledgeArticleIndexPageSerializer(BasePageSerializer):
    articles = serializers.SerializerMethodField()
    subtitle = serializers.SerializerMethodField()
    
    class Meta:
        model = KnowledgeArticleIndexPage
        fields = BasePageSerializer.Meta.fields + ['intro', 'articles', 'subtitle']

    def get_subtitle(self, obj):
        article_count = ArticlePage.objects.live().filter(
            categories__category__name__in=['Language', 'Media']
        ).distinct().count()
        return f"Explore {article_count} articles on Language and Media"

    def get_articles(self, obj):
        articles = ArticlePage.objects.live().filter(
            categories__category__name__in=['Language', 'Media']
        ).distinct().specific()
        return ArticleSerializer(articles, many=True, context=self.context).data