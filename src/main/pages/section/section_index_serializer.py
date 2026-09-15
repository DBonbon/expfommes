# src/main/pages/section/section_index_serializer.py
from main.pages.section.section_index import SectionIndexPage
from main.pages.base_serializer import BasePageSerializer
from wagtail.models import Page
from rest_framework import serializers


class ChildPageSerializer(serializers.ModelSerializer):
    first_image = serializers.SerializerMethodField()
    intro = serializers.SerializerMethodField()
    meta = serializers.SerializerMethodField()
    page_type = serializers.SerializerMethodField()

    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url', 'first_image', 'intro', 'meta', 'page_type']

    def get_page_type(self, obj):
        return obj.specific_class.__name__

    def get_intro(self, obj):
        specific = obj.specific
        if hasattr(specific, 'intro') and specific.intro:
            return specific.intro
        return None

    def get_first_image(self, obj):
        specific = obj.specific
        image = specific.get_first_image() if hasattr(specific, 'get_first_image') else None
        if isinstance(image, dict):
            return image
        if image:
            return {
                'url': image.file.url,
                'alt': getattr(image, 'alt', ''),
                'title': getattr(image, 'title', ''),
                'width': image.width,
                'height': image.height,
            }
        return None

    def get_meta(self, obj):
        specific = obj.specific
        meta_stream = getattr(specific, 'meta', None)
        if not meta_stream:
            return {}
        for block in meta_stream:
            if block.block_type == 'meta':
                value = block.value
                return {
                    'start_date': str(value.get('start_date')) if value.get('start_date') else None,
                    'release_date': str(value.get('release_date')) if value.get('release_date') else None,
                    'technologies': list(value.get('technologies', [])),
                    'status': value.get('status'),
                    'developers': list(value.get('developers', [])),
                    'project_type': value.get('project_type'),
                    'version': value.get('version'),
                }
        return {}


class SectionIndexPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()

    class Meta:
        model = SectionIndexPage
        fields = BasePageSerializer.Meta.fields + [
            'intro',
            'show_author_articles',
            'filter_topics',
            'children',
        ]

    def get_children(self, obj):
        from main.pages.article import ArticlePage
        from main.pages.tool import ToolPage
        from main.pages.project import ProjectPage
        from main.pages.topic import TopicPage
        from main.pages.author import AuthorPage  # adjust import if needed

        PAGE_TYPE_MAP = {
            'article': ArticlePage,
            'tool': ToolPage,
            'project': ProjectPage,
            'topic': TopicPage,
        }

        page_type = obj.page_type
        topic_ids = list(obj.filter_topics.values_list("id", flat=True))
        if not page_type:
            return []

        page_class = PAGE_TYPE_MAP.get(page_type)
        if not page_class:
            return []

        # Mode 1: author's own articles — walk up to find the AuthorPage ancestor
        if page_type == 'article' and obj.show_author_articles:
            author_page = (
                obj.get_ancestors()
                .type(AuthorPage)
                .last()
            )
            if not author_page:
                return []
            qs = ArticlePage.objects.live().descendant_of(author_page).filter(locale=obj.locale)
            return ChildPageSerializer(qs, many=True).data

        # Mode 2: topic-filtered articles
        if page_type == 'article' and topic_ids:
            qs = ArticlePage.objects.live().filter(topics__id__in=topic_ids, locale=obj.locale).distinct()
            return ChildPageSerializer(qs, many=True).data

        # Mode 3: fallback — original tree-walk (siblings under same parent)
        parent = obj.get_parent()
        if not parent:
            return []
        qs = parent.get_descendants().live().type(page_class).filter(locale=obj.locale).exclude(id=obj.id)
        return ChildPageSerializer(qs, many=True).data