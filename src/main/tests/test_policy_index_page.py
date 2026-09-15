# src/main/tests/test_policy_index_page.py
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import rule_indexPageFactory
from ..pages import rule_indexPageSerializer


class rule_indexPageTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)

    def test_get_serializer_class(self):
        page = rule_indexPageFactory.create(title="rule_index", parent=self.root_page)
        self.assertEqual(page.get_serializer_class(), rule_indexPageSerializer)

    def test_json_representation(self):
        page = rule_indexPageFactory.create(title="rule_index", parent=self.root_page)

        data = page.get_component_data({})

        self.assertTrue("component_props" in data)
        self.assertTrue("title" in data["component_props"])
        self.assertEqual("rule_index", data["component_props"]["title"])
