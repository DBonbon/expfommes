from main.pages.member_section.member_article_index import MemberArticleIndexPage
from main.pages.base_serializer import BasePageSerializer
from main.pages.article import ArticlePage
from rest_framework import serializers
from wagtail.models import Page


class MemberArticleSerializer(serializers.ModelSerializer):
    author = serializers.SerializerMethodField()
    first_image = serializers.SerializerMethodField()
    intro = serializers.SerializerMethodField()

    class Meta:
        model = Page
        fields = [
            "id",
            "title",
            "url",
            "full_url",
            "author",
            "first_image",
            "intro",
        ]

    def get_author(self, obj):
        parent = obj.get_parent()
        return parent.specific.title if parent else None

    def get_intro(self, obj):
        article = obj.specific
        if hasattr(article, "intro"):
            return article.intro
        return None

    def get_first_image(self, obj):
        article = obj.specific
        if hasattr(article, "get_first_image"):
            return article.get_first_image()
        return None


class MemberArticleIndexPageSerializer(BasePageSerializer):
    articles = serializers.SerializerMethodField()
    subtitle = serializers.SerializerMethodField()

    class Meta:
        model = MemberArticleIndexPage
        fields = BasePageSerializer.Meta.fields + [
            "intro",
            "subtitle",
            "articles",
        ]

    # -----------------------------------------
    # Helpers
    # -----------------------------------------

    def get_parent_author(self, obj):
        """
        MemberArticleIndexPage lives under AuthorPage.
        We fetch that parent.
        """
        return obj.get_parent().specific

    def get_subtitle(self, obj):
        parent = self.get_parent_author(obj)

        article_count = (
            parent.get_children()
            .type(ArticlePage)
            .live()
            .count()
        )

        return f"Explore {article_count} articles"

    def get_articles(self, obj):
        parent = self.get_parent_author(obj)

        articles = (
            parent.get_children()
            .type(ArticlePage)
            .live()
            .specific()
        )

        return MemberArticleSerializer(
            articles,
            many=True,
            context=self.context,
        ).data