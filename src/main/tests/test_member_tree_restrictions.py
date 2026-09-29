# src/main/tests/test_member_tree_restrictions.py
# Step 3 gate: FendAppPage, ToolPage and FictionaryIndexPage refuse to be created anywhere
# inside a member's own tree, including nested under a SectionLandingPage a member added
# themselves - and stay creatable everywhere else on the site.
#
# can_create_at is a classmethod Wagtail's admin UI consults; it is not enforced by
# add_child at the ORM level, so we call it directly against real, saved parent pages.
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import MemberPageFactory, MembersIndexPageFactory
from ..pages.fend_app import FendAppPage
from ..pages.tool import ToolPage
from ..pages.fictionary_index import FictionaryIndexPage
from ..pages.section.section_landing import SectionLandingPage


class MemberTreeRestrictionsTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)

        self.members_index = MembersIndexPageFactory.create(title="Members", parent=self.root_page)
        self.member_page = MemberPageFactory.create(title="A Member", parent=self.members_index)

        # a landing page a member added under their own page - the loophole this step closes
        self.member_landing = self.member_page.add_child(
            instance=SectionLandingPage(title="Member's landing", slug="member-landing")
        )

        # a landing page NOT under any member - the control case that must stay allowed
        self.site_landing = self.root_page.add_child(
            instance=SectionLandingPage(title="Site landing", slug="site-landing")
        )

    def test_blocked_directly_under_member_page(self):
        for page_type in (FendAppPage, ToolPage, FictionaryIndexPage):
            self.assertFalse(page_type.can_create_at(self.member_page), page_type.__name__)

    def test_blocked_under_members_index(self):
        for page_type in (FendAppPage, ToolPage, FictionaryIndexPage):
            self.assertFalse(page_type.can_create_at(self.members_index), page_type.__name__)

    def test_blocked_nested_under_a_landing_page_inside_member_tree(self):
        for page_type in (FendAppPage, ToolPage, FictionaryIndexPage):
            self.assertFalse(page_type.can_create_at(self.member_landing), page_type.__name__)

    def test_still_allowed_under_a_landing_page_outside_member_tree(self):
        for page_type in (FendAppPage, ToolPage, FictionaryIndexPage):
            self.assertTrue(page_type.can_create_at(self.site_landing), page_type.__name__)
