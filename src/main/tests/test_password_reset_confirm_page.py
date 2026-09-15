# src/main/tests/test_password_reset_confirm_page.py
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import PasswordResetConfirmPageFactory
from ..pages import PasswordResetConfirmPageSerializer


class PasswordResetConfirmPageTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)

    def test_get_serializer_class(self):
        page = PasswordResetConfirmPageFactory.create(title="PasswordResetConfirm", parent=self.root_page)
        self.assertEqual(page.get_serializer_class(), PasswordResetConfirmPageSerializer)

    def test_json_representation(self):
        page = PasswordResetConfirmPageFactory.create(title="PasswordResetConfirm", parent=self.root_page)

        data = page.get_component_data({})

        self.assertTrue("component_props" in data)
        self.assertTrue("title" in data["component_props"])
        self.assertEqual("PasswordResetConfirm", data["component_props"]["title"])
