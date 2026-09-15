# src/main/tests/test_verification_sent_page.py
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import VerificationSentPageFactory
from ..pages import VerificationSentPageSerializer


class VerificationSentPageTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)

    def test_get_serializer_class(self):
        page = VerificationSentPageFactory.create(title="VerificationSent", parent=self.root_page)
        self.assertEqual(page.get_serializer_class(), VerificationSentPageSerializer)

    def test_json_representation(self):
        page = VerificationSentPageFactory.create(title="VerificationSent", parent=self.root_page)

        data = page.get_component_data({})

        self.assertTrue("component_props" in data)
        self.assertTrue("title" in data["component_props"])
        self.assertEqual("VerificationSent", data["component_props"]["title"])
