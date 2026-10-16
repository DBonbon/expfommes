# src/main/tests/test_member_page_landing.py
# Step 2 gate: MemberPage exposes landing-style fields; the private draft never reaches the API.
# Uses a real request object, so it does not hit the get_csrf_token(None) problem in the older tests.
from django.test import RequestFactory
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import MemberPageFactory
from ..pages import MemberPageSerializer


class MemberPageLandingFieldsTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)
        self.request = RequestFactory().get("/")

    def _data(self, page):
        return MemberPageSerializer(page, context={"request": self.request}).data

    def test_landing_style_keys_present(self):
        page = MemberPageFactory.create(title="Member", parent=self.root_page)
        data = self._data(page)
        for key in ("intro", "body", "topics", "children", "articles", "user_info", "article_count"):
            self.assertIn(key, data)

    def test_topics_empty_by_default(self):
        page = MemberPageFactory.create(title="Member", parent=self.root_page)
        self.assertEqual(self._data(page)["topics"], [])

    def test_intro_is_served(self):
        page = MemberPageFactory.create(title="Member", parent=self.root_page, intro="<p>Hello</p>")
        self.assertIn("Hello", self._data(page)["intro"])

    def test_draft_is_never_served(self):
        page = MemberPageFactory.create(title="Member", parent=self.root_page, draft="<p>secret notes</p>")
        data = self._data(page)
        self.assertNotIn("draft", data)
        self.assertNotIn("secret notes", str(dict(data)))
