# src/main/tests/test_knowledge_article_index_page.py
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import knowledge_article_indexPageFactory
from ..pages import knowledge_article_indexPageSerializer


class knowledge_article_indexPageTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)

    def test_get_serializer_class(self):
        page = knowledge_article_indexPageFactory.create(title="knowledge_article_index", parent=self.root_page)
        self.assertEqual(page.get_serializer_class(), knowledge_article_indexPageSerializer)

    def test_json_representation(self):
        page = knowledge_article_indexPageFactory.create(title="knowledge_article_index", parent=self.root_page)

        data = page.get_component_data({})

        self.assertTrue("component_props" in data)
        self.assertTrue("title" in data["component_props"])
        self.assertEqual("knowledge_article_index", data["component_props"]["title"])
