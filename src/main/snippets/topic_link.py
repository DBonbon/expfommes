# src/main/snippets/topic_link.py
# main/snippets/topic_link.py
from wagtail.rich_text import LinkHandler
from wagtail.models import Page


class TopicPageLinkHandler(LinkHandler):
    identifier = "page"

    @classmethod
    def expand_db_attributes(cls, attrs):
        try:
            from main.pages.topic import TopicPage
            page = Page.objects.get(pk=attrs["id"]).specific
            if isinstance(page, TopicPage):
                return (
                    f'<a href="{page.get_url()}" '
                    f'data-linktype="topic" '
                    f'data-topic-id="{page.pk}">'
                )
        except Page.DoesNotExist:
            pass
        return None