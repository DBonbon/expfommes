# src/main/tests/test_policy_bodies_isolation.py
# Step 5 gate: PolicyIndexPageSerializer.get_bodies only returns GovUnitPage
# instances from the SAME GovLandingPage root as the page being served - not
# Fommes's own bodies leaking into a member's API response, and not one
# member's bodies leaking into another's or into Fommes's.
from django.test import RequestFactory
from wagtail.test.utils import WagtailPageTests
from wagtail_factories import SiteFactory

from ..factories.base_page import BasePageFactory
from ..factories._page import MemberPageFactory, MembersIndexPageFactory
from ..pages.home import HomePage
from ..pages.gov.gov_landing import GovLandingPage
from ..pages.gov.policy_index import PolicyIndexPage
from ..pages.gov.gov_unit_index import GovUnitIndexPage
from ..pages.gov.gov_unit import GovUnitPage
from ..pages.gov.policy_index_serializer import PolicyIndexPageSerializer


class PolicyBodiesIsolationTest(WagtailPageTests):
    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)
        self.request = RequestFactory().get("/")

        self.home = self.root_page.add_child(instance=HomePage(title="Home", slug="home"))
        self.members_index = MembersIndexPageFactory.create(title="Members", parent=self.home)

        self.member_a = MemberPageFactory.create(title="Alice", parent=self.members_index)
        self.member_a.governance_enabled = True
        self.member_a.save()

        self.member_b = MemberPageFactory.create(title="Bob", parent=self.members_index)
        self.member_b.governance_enabled = True
        self.member_b.save()

        # Fommes's own registry, under Home
        self.fommes_policy = self._build_registry(self.home, "Fommes", "FOMMES-BOARD")
        # Alice's own registry, under her MemberPage
        self.alice_policy = self._build_registry(self.member_a, "Alice", "ALICE-BOARD")
        # Bob's own registry, under his MemberPage
        self.bob_policy = self._build_registry(self.member_b, "Bob", "BOB-BOARD")

    def _build_registry(self, parent, label, unit_code):
        gov = parent.add_child(instance=GovLandingPage(title=f"{label} governance", slug=f"{label.lower()}-gov"))
        policy = gov.add_child(instance=PolicyIndexPage(title=f"{label} policies", slug=f"{label.lower()}-policies"))
        gov_unit_index = gov.add_child(
            instance=GovUnitIndexPage(title=f"{label} bodies", slug=f"{label.lower()}-bodies")
        )
        gov_unit_index.add_child(instance=GovUnitPage(
            title=f"{label} board", slug=f"{label.lower()}-board",
            code=unit_code, is_constitutional_level=True,
        ))
        return policy

    def _codes(self, policy_page):
        data = PolicyIndexPageSerializer(policy_page, context={"request": self.request}).data
        return {b["code"] for b in data["bodies"]}

    def test_fommes_sees_only_its_own_body(self):
        self.assertEqual(self._codes(self.fommes_policy), {"FOMMES-BOARD"})

    def test_alice_sees_only_her_own_body(self):
        self.assertEqual(self._codes(self.alice_policy), {"ALICE-BOARD"})

    def test_bob_sees_only_his_own_body(self):
        self.assertEqual(self._codes(self.bob_policy), {"BOB-BOARD"})

    def test_no_cross_contamination_anywhere(self):
        fommes = self._codes(self.fommes_policy)
        alice = self._codes(self.alice_policy)
        bob = self._codes(self.bob_policy)
        self.assertTrue(fommes.isdisjoint(alice))
        self.assertTrue(fommes.isdisjoint(bob))
        self.assertTrue(alice.isdisjoint(bob))
