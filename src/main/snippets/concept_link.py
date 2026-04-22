# src/main/snippets/concept_link.py
from wagtail.rich_text import LinkHandler
from wagtail.models import Page


class ConceptPageLinkHandler(LinkHandler):
    identifier = "page"

    @classmethod
    def expand_db_attributes(cls, attrs):
        try:
            from main.pages.concept import ConceptPage
            page = Page.objects.get(pk=attrs["id"]).specific
            if isinstance(page, ConceptPage):
                return (
                    f'<a href="{page.get_url()}" '
                    f'data-linktype="concept" '
                    f'data-concept-id="{page.pk}">'
                )
        except Page.DoesNotExist:
            pass
        return None