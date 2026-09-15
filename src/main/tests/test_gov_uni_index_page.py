# src/main/tests/test_gov_uni_index_page.py
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import gov_uni_indexPageFactory
from ..pages import gov_uni_indexPageSerializer


class gov_uni_indexPageTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)

    def test_get_serializer_class(self):
        page = gov_uni_indexPageFactory.create(title="gov_uni_index", parent=self.root_page)
        self.assertEqual(page.get_serializer_class(), gov_uni_indexPageSerializer)

    def test_json_representation(self):
        page = gov_uni_indexPageFactory.create(title="gov_uni_index", parent=self.root_page)

        data = page.get_component_data({})

        self.assertTrue("component_props" in data)
        self.assertTrue("title" in data["component_props"])
        self.assertEqual("gov_uni_index", data["component_props"]["title"])
