# src/main/pages/members_index_serializer.py
# main/pages/members_index_serializer.py
from . import MembersIndexPage
from .member import MemberPage
from .base_serializer import BasePageSerializer
from rest_framework import serializers
from wagtail.models import Page
from wagtail.rich_text import expand_db_html

class MemberCardSerializer(serializers.ModelSerializer):
    """Serializer for author pages with rich user information"""
    user_info = serializers.SerializerMethodField()
    
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url', 'user_info']
    
    def get_user_info(self, obj):
        """Get user info for each author"""
        try:
            # Convert Page to specific MemberPage
            author_page = obj.specific
            if hasattr(author_page, 'get_user_info'):
                return author_page.get_user_info()
        except Exception as e:
            print(f"Error getting user info: {e}")
        return None

class MembersIndexPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()
    
    class Meta:
        model = MembersIndexPage
        fields = BasePageSerializer.Meta.fields + [
            'children',
            'intro',]
    
    def get_children(self, obj):
        """Returns child MemberPages with their user info"""
        if not obj or not obj.pk:
            return []
        
        try:
            # Get all live children
            children = obj.get_children().live()
            
            # Filter to only MemberPage types
            author_children = children.type(MemberPage)
            
            # Serialize with MemberCardSerializer to include user_info
            return MemberCardSerializer(
                author_children, 
                many=True, 
                context=self.context
            ).data
            
        except Exception as e:
            print(f"Error getting children: {e}")
            return []