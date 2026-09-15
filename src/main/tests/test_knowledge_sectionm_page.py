# src/main/tests/test_knowledge_sectionm_page.py
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import knowledge_sectionmPageFactory
from ..pages import knowledge_sectionmPageSerializer


class knowledge_sectionmPageTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)

    def test_get_serializer_class(self):
        page = knowledge_sectionmPageFactory.create(title="knowledge_sectionm", parent=self.root_page)
        self.assertEqual(page.get_serializer_class(), knowledge_sectionmPageSerializer)

    def test_json_representation(self):
        page = knowledge_sectionmPageFactory.create(title="knowledge_sectionm", parent=self.root_page)

        data = page.get_component_data({})

        self.assertTrue("component_props" in data)
        self.assertTrue("title" in data["component_props"])
        self.assertEqual("knowledge_sectionm", data["component_props"]["title"])
