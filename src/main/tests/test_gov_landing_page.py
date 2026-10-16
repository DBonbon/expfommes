# src/main/tests/test_gov_landing_page.py
# Step 4 gate: GovLandingPage becomes the only parent PolicyIndexPage/GovUnitIndexPage
# accept; one is allowed under HomePage and one under each MemberPage; the two former
# loopholes (SectionLandingPage, SectionContentPage) are closed; MemberPage carries the
# new governance_enabled field, off by default (step 5 gates on it, not tested here).
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import MemberPageFactory, MembersIndexPageFactory
from ..pages.home import HomePage
from ..pages.section.section_landing import SectionLandingPage
from ..pages.section.section_content import SectionContentPage
from ..pages.gov.gov_landing import GovLandingPage
from ..pages.gov.policy_index import PolicyIndexPage
from ..pages.gov.gov_unit_index import GovUnitIndexPage


class GovLandingPageTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)

        self.home = self.root_page.add_child(instance=HomePage(title="Home", slug="home"))
        self.members_index = MembersIndexPageFactory.create(title="Members", parent=self.home)
        self.member_page = MemberPageFactory.create(title="Alice", parent=self.members_index)

        self.site_landing = self.home.add_child(
            instance=SectionLandingPage(title="Some section", slug="some-section")
        )
        self.site_content = self.site_landing.add_child(
            instance=SectionContentPage(title="Some content", slug="some-content")
        )

    # ---- where GovLandingPage itself may be created ----

    def test_allowed_under_home(self):
        self.assertTrue(GovLandingPage.can_create_at(self.home))

    def test_blocked_under_member_page_by_default(self):
        # governance_enabled defaults False - step 5's phase gate
        self.assertFalse(GovLandingPage.can_create_at(self.member_page))

    def test_allowed_under_member_page_once_enabled(self):
        self.member_page.governance_enabled = True
        self.member_page.save()
        self.assertTrue(GovLandingPage.can_create_at(self.member_page))

    def test_blocked_again_once_disabled(self):
        self.member_page.governance_enabled = True
        self.member_page.save()
        self.member_page.governance_enabled = False
        self.member_page.save()
        self.assertFalse(GovLandingPage.can_create_at(self.member_page))

    def test_not_allowed_under_a_plain_landing_page(self):
        self.assertFalse(GovLandingPage.can_create_at(self.site_landing))

    def test_max_one_per_parent(self):
        self.home.add_child(instance=GovLandingPage(title="Governance", slug="governance"))
        self.assertFalse(GovLandingPage.can_create_at(self.home))
        # a member's own root is a separate parent - but still gated by governance_enabled
        self.member_page.governance_enabled = True
        self.member_page.save()
        self.assertTrue(GovLandingPage.can_create_at(self.member_page))

    # ---- the two loopholes this step closes ----

    def test_policy_index_no_longer_allowed_under_section_landing(self):
        self.assertFalse(PolicyIndexPage.can_create_at(self.site_landing))

    def test_policy_index_no_longer_allowed_under_section_content(self):
        self.assertFalse(PolicyIndexPage.can_create_at(self.site_content))

    def test_gov_unit_index_no_longer_allowed_under_section_landing(self):
        self.assertFalse(GovUnitIndexPage.can_create_at(self.site_landing))

    def test_gov_unit_index_no_longer_allowed_under_section_content(self):
        self.assertFalse(GovUnitIndexPage.can_create_at(self.site_content))

    # ---- the two index pages under their new, only allowed parent ----

    def test_policy_index_allowed_under_gov_landing(self):
        gov = self.home.add_child(instance=GovLandingPage(title="Governance", slug="governance"))
        self.assertTrue(PolicyIndexPage.can_create_at(gov))

    def test_gov_unit_index_allowed_under_gov_landing(self):
        gov = self.home.add_child(instance=GovLandingPage(title="Governance", slug="governance"))
        self.assertTrue(GovUnitIndexPage.can_create_at(gov))

    def test_index_pages_max_one_each_per_gov_landing(self):
        gov = self.home.add_child(instance=GovLandingPage(title="Governance", slug="governance"))
        gov.add_child(instance=PolicyIndexPage(title="Policies", slug="policies"))
        self.assertFalse(PolicyIndexPage.can_create_at(gov))
        # the other index type is unaffected
        self.assertTrue(GovUnitIndexPage.can_create_at(gov))

    # ---- the new field ----

    def test_governance_enabled_defaults_false(self):
        self.assertFalse(self.member_page.governance_enabled)
