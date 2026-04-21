# src/main/concept_link.py
from wagtail.rich_text import LinkHandler
from wagtail.admin.rich_text.converters.html_to_contentstate import (
    LinkElementHandler,
)


class ConceptLinkHandler(LinkHandler):
    identifier = "concept"

    @classmethod
    def get_model(cls):
        from main.pages.concept import ConceptPage
        return ConceptPage

    @classmethod
    def get_instance(cls, attrs):
        model = cls.get_model()
        return model.objects.get(pk=attrs["id"])

    @classmethod
    def expand_db_attributes(cls, attrs):
        try:
            concept = cls.get_instance(attrs)
            return (
                f'<a href="{concept.get_url()}" '
                f'data-linktype="concept" '
                f'data-concept-id="{concept.pk}">'
            )
        except Exception:
            return "<a>"