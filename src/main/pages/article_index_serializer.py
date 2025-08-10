from main.pages.article_index import ArticleIndexPage
from main.pages.article import ArticlePage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.models import Page
from wagtail.rich_text import expand_db_html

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
        article = obj.specific  # Get the specific ArticlePage instance
        
        for block in article.body:
            # Check image_text block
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
            
            # Check image_carousel block (first image in list)
            elif block.block_type == 'image_carousel':
                if block.value and len(block.value) > 0:
                    image = block.value[0]  # First image in carousel
                    if image:
                        return {
                            'url': image.file.url,
                            'alt': getattr(image, 'alt', ''),
                            'title': getattr(image, 'title', ''),
                            'width': image.width,
                            'height': image.height
                        }
            
            # Check thumbnail_gallery block (first image in list)
            elif block.block_type == 'thumbnail_gallery':
                if block.value and len(block.value) > 0:
                    image = block.value[0]  # First image in gallery
                    if image:
                        return {
                            'url': image.file.url,
                            'alt': getattr(image, 'alt', ''),
                            'title': getattr(image, 'title', ''),
                            'width': image.width,
                            'height': image.height
                        }
            
            # Check feature_block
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
        
        return None  # No image found - frontend can use background color

class ArticleIndexPageSerializer(BasePageSerializer):
    articles = serializers.SerializerMethodField()
    subtitle = serializers.SerializerMethodField()  # Add subtitle
    
    class Meta:
        model = ArticleIndexPage
        fields = BasePageSerializer.Meta.fields + ['articles', 'subtitle']
    
    def get_subtitle(self, obj):
        """ Generate a subtitle based on article count """
        article_count = ArticlePage.objects.live().count()
        return f"Explore {article_count} articles from our authors"
    
    def get_articles(self, obj):
        """ Returns all articles from all author pages """
        # Get all articles regardless of hierarchy - they're children of AuthorPages
        articles = ArticlePage.objects.live().specific()
        
        return ArticleSerializer(articles, many=True, context=self.context).data
    
    # Alternative method if the above doesn't work:
    def get_articles_alternative(self, obj):
        """ Get articles from all AuthorPages regardless of hierarchy """
        # Get all AuthorPages from anywhere in the site
        author_pages = AuthorPage.objects.live().specific()
        
        all_articles = []
        for author_page in author_pages:
            articles = author_page.get_children().live().type(ArticlePage).specific()
            all_articles.extend(list(articles))
        
        # Debug line - remove this after testing
        print(f"DEBUG: Found {len(all_articles)} articles through all authors")
        
        return ArticleSerializer(all_articles, many=True, context=self.context).data