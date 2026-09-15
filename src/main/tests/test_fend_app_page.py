# src/main/tests/test_fend_app_page.py
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import FendAppPageFactory
from ..pages import FendAppPageSerializer


class FendAppPageTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)

    def test_get_serializer_class(self):
        page = FendAppPageFactory.create(title="FendApp", parent=self.root_page)
        self.assertEqual(page.get_serializer_class(), FendAppPageSerializer)

    def test_json_representation(self):
        page = FendAppPageFactory.create(title="FendApp", parent=self.root_page)

        data = page.get_component_data({})

        self.assertTrue("component_props" in data)
        self.assertTrue("title" in data["component_props"])
        self.assertEqual("FendApp", data["component_props"]["title"])
