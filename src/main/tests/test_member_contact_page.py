# src/main/tests/test_member_contact_page.py
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import member_contactPageFactory
from ..pages import member_contactPageSerializer


class member_contactPageTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)

    def test_get_serializer_class(self):
        page = member_contactPageFactory.create(title="member_contact", parent=self.root_page)
        self.assertEqual(page.get_serializer_class(), member_contactPageSerializer)

    def test_json_representation(self):
        page = member_contactPageFactory.create(title="member_contact", parent=self.root_page)

        data = page.get_component_data({})

        self.assertTrue("component_props" in data)
        self.assertTrue("title" in data["component_props"])
        self.assertEqual("member_contact", data["component_props"]["title"])
