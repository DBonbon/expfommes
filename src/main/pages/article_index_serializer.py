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
        """Extract the first image from the article's StreamField body"""
        article = obj.specific
        
        for block in article.body:
            if block.block_type == 'image_text':
                image = block.value.get('image')
                if image:
                    return {
                        'url': image.file.url,
                        'alt': getattr(image, 'alt', ''),
                        'title': getattr(image, 'title', ''),
                        'width': image.width,
                        'height': image.height
                    }
            elif block.block_type == 'image_carousel':
                if block.value and len(block.value) > 0:
                    image = block.value[0]
                    if image:
                        return {
                            'url': image.file.url,
                            'alt': getattr(image, 'alt', ''),
                            'title': getattr(image, 'title', ''),
                            'width': image.width,
                            'height': image.height
                        }
            elif block.block_type == 'thumbnail_gallery':
                if block.value and len(block.value) > 0:
                    image = block.value[0]
                    if image:
                        return {
                            'url': image.file.url,
                            'alt': getattr(image, 'alt', ''),
                            'title': getattr(image, 'title', ''),
                            'width': image.width,
                            'height': image.height
                        }
            elif block.block_type == 'feature_block':
                image = block.value.get('image')
                if image:
                    return {
                        'url': image.file.url,
                        'alt': getattr(image, 'alt', ''),
                        'title': getattr(image, 'title', ''),
                        'width': image.width,
                        'height': image.height
                    }
        return None

class ArticleIndexPageSerializer(BasePageSerializer):
    articles = serializers.SerializerMethodField()
    subtitle = serializers.SerializerMethodField()
    
    class Meta:
        model = ArticleIndexPage
        fields = BasePageSerializer.Meta.fields + ['intro', 'articles', 'subtitle']
    
    def get_subtitle(self, obj):
        """ Generate a subtitle based on article count """
        article_count = ArticlePage.objects.live().count()
        return f"Explore {article_count} articles from our authors"
    
    def get_articles(self, obj):
        """ Returns all articles from all author pages """
        articles = ArticlePage.objects.live().specific()
        return ArticleSerializer(articles, many=True, context=self.context).data