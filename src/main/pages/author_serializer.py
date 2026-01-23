from main.pages.author import AuthorPage
from main.pages.article import ArticlePage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.models import Page

class ArticleSerializer(serializers.ModelSerializer):
    """Serializer for article pages - used for author's articles list."""
    author = serializers.SerializerMethodField()
    first_image = serializers.SerializerMethodField()
    intro = serializers.SerializerMethodField()
   
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url', 'author', 'first_image', 'intro']
   
    def get_author(self, obj):
        """Get parent title safely"""
        try:
            parent = obj.get_parent()
            if parent:
                return parent.specific.title
        except:
            pass
        return None
   
    def get_intro(self, obj):
        """Get the intro text from the article"""
        try:
            article = obj.specific
            if hasattr(article, 'intro') and article.intro:
                return article.intro
        except:
            pass
        return None
   
    def get_first_image(self, obj):
        """Use the ArticlePage's get_first_image method"""
        try:
            article = obj.specific
            if hasattr(article, 'get_first_image') and callable(article.get_first_image):
                return article.get_first_image()
        except:
            pass
        return None

class ChildPageSerializer(serializers.ModelSerializer):
    """Serializer for non-article child pages"""
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url']

class AuthorPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()
    articles = serializers.SerializerMethodField()
    user_info = serializers.SerializerMethodField()
    
    class Meta:
        model = AuthorPage
        fields = BasePageSerializer.Meta.fields + [
            'children',
            'articles', 
            'user_info',
        ]
    
    def get_user_info(self, obj):
        """Returns linked user information - safe for new pages"""
        if not obj or not obj.pk:
            return None
        
        try:
            if hasattr(obj, 'get_user_info') and callable(obj.get_user_info):
                return obj.get_user_info()
        except:
            pass
        return None
    
    def get_articles(self, obj):
        """Returns all ArticlePage children - safe for new pages with no children"""
        if not obj or not obj.pk:
            return []
        
        try:
            # Check if page has any children at all first
            if not obj.get_children().exists():
                return []
            
            if hasattr(obj, 'get_articles') and callable(obj.get_articles):
                articles = obj.get_articles()
                if articles and articles.exists():
                    return ArticleSerializer(articles, many=True, context=self.context).data
        except:
            pass
        return []
    
    def get_children(self, obj):
        """Returns other child pages - safe for new pages with no children"""
        if not obj or not obj.pk:
            return []
        
        try:
            # Check if page has any children at all first
            all_children = obj.get_children()
            if not all_children.exists():
                return []
            
            # Filter out articles
            children = all_children.live().in_menu().not_type(ArticlePage)
            if children.exists():
                return ChildPageSerializer(children, many=True, context=self.context).data
        except:
            pass
        return []