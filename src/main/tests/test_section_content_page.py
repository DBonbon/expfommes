# src/main/tests/test_section_content_page.py
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import section_contentPageFactory
from ..pages import section_contentPageSerializer


class section_contentPageTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)

    def test_get_serializer_class(self):
        page = section_contentPageFactory.create(title="section_content", parent=self.root_page)
        self.assertEqual(page.get_serializer_class(), section_contentPageSerializer)

    def test_json_representation(self):
        page = section_contentPageFactory.create(title="section_content", parent=self.root_page)

        data = page.get_component_data({})

        self.assertTrue("component_props" in data)
        self.assertTrue("title" in data["component_props"])
        self.assertEqual("section_content", data["component_props"]["title"])
