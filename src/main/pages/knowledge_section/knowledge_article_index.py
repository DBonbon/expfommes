from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin

from main.pages.base import BasePage


class KnowledgeArticleIndexPage(HeadlessPreviewMixin, BasePage):
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.knwoledge_section.knowledge_article_index_serializer.KnowledgeArticleIndexPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("KnowledgeArticleIndex")
