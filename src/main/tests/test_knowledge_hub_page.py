# src/main/tests/test_knowledge_hub_page.py
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import knowledge_hubPageFactory
from ..pages import knowledge_hubPageSerializer


class knowledge_hubPageTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)

    def test_get_serializer_class(self):
        page = knowledge_hubPageFactory.create(title="knowledge_hub", parent=self.root_page)
        self.assertEqual(page.get_serializer_class(), knowledge_hubPageSerializer)

    def test_json_representation(self):
        page = knowledge_hubPageFactory.create(title="knowledge_hub", parent=self.root_page)

        data = page.get_component_data({})

        self.assertTrue("component_props" in data)
        self.assertTrue("title" in data["component_props"])
        self.assertEqual("knowledge_hub", data["component_props"]["title"])
