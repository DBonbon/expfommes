# src/main/tests/test_section_landing_page.py
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import section_landingPageFactory
from ..pages import section_landingPageSerializer


class section_landingPageTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)

    def test_get_serializer_class(self):
        page = section_landingPageFactory.create(title="section_landing", parent=self.root_page)
        self.assertEqual(page.get_serializer_class(), section_landingPageSerializer)

    def test_json_representation(self):
        page = section_landingPageFactory.create(title="section_landing", parent=self.root_page)

        data = page.get_component_data({})

        self.assertTrue("component_props" in data)
        self.assertTrue("title" in data["component_props"])
        self.assertEqual("section_landing", data["component_props"]["title"])
