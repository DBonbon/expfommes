from .base_page import BasePageFactory
from ..pages. import KnowledgePage


class KnowledgePageFactory(BasePageFactory):
    class Meta:
        model = KnowledgePage
