# src/customuser/tests/test_member_own_permissions.py
# Step 6 / D-065 gate.
#
# IMPORTANT: user_registration_handler (customuser/signals.py) now calls
# grant_own_page_permissions as part of the post_save signal on User. Any
# test that creates a user via User.objects.create_user() AND separately,
# manually creates a MemberPage for that same user will collide with what
# the signal already did (same title, same parent -> BasePage.clean()'s
# sibling-title check fires). GrantOwnPagePermissionsTest and
# MiddlewareIgnoresPersonalGroupTest therefore disconnect the signal for the
# duration of their setUp, so they get genuine manual control over page
# creation. OnboardingSignalGrantsPermissionsTest deliberately does NOT
# disconnect it - that test's whole point is the signal's own behavior.
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.db.models.signals import post_save
from django.test import Client, TestCase
from wagtail.models import GroupPagePermission
from wagtail_factories import SiteFactory

from main.factories.base_page import BasePageFactory
from main.factories._page import MembersIndexPageFactory
from main.pages.home import HomePage
from main.pages.member import MemberPage

from .. import signals as customuser_signals
from ..member_permissions import grant_own_page_permissions, member_own_group_name

User = get_user_model()


class GrantOwnPagePermissionsTest(TestCase):
    def setUp(self):
        post_save.disconnect(customuser_signals.user_registration_handler, sender=User)
        self.addCleanup(
            post_save.connect, customuser_signals.user_registration_handler, sender=User
        )

        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)
        self.home = self.root_page.add_child(instance=HomePage(title="Home", slug="home"))
        self.members_index = MembersIndexPageFactory.create(title="Members", parent=self.home)
        self.user = User.objects.create_user(username="permtest", email="p@example.test", password="x")

    def _make_member_page(self, slug="permtest"):
        page = MemberPage(title=self.user.username, slug=slug, user=self.user, owner=self.user)
        self.members_index.add_child(instance=page)
        page.save_revision().publish()
        return page

    def test_no_page_returns_none(self):
        self.assertIsNone(grant_own_page_permissions(self.user))

    def test_creates_group_with_exactly_five_permissions(self):
        self._make_member_page()
        group = grant_own_page_permissions(self.user)
        self.assertEqual(group.name, member_own_group_name(self.user))
        codenames = sorted(
            GroupPagePermission.objects.filter(group=group).values_list("permission__codename", flat=True)
        )
        self.assertEqual(codenames, ["add_page", "change_page", "lock_page", "publish_page", "unlock_page"])

    def test_bulk_delete_not_granted(self):
        self._make_member_page()
        group = grant_own_page_permissions(self.user)
        self.assertFalse(
            GroupPagePermission.objects.filter(group=group, permission__codename="bulk_delete_page").exists()
        )

    def test_user_added_to_group(self):
        self._make_member_page()
        grant_own_page_permissions(self.user)
        self.assertIn(member_own_group_name(self.user), self.user.groups.values_list("name", flat=True))

    def test_idempotent(self):
        self._make_member_page()
        grant_own_page_permissions(self.user)
        grant_own_page_permissions(self.user)
        group = Group.objects.get(name=member_own_group_name(self.user))
        self.assertEqual(GroupPagePermission.objects.filter(group=group).count(), 5)

    def test_covers_every_translation(self):
        # distinct slugs AND distinct titles - a sibling-title collision here would be
        # my test's bug, not the thing under test, so make them unambiguous
        page_en = self._make_member_page(slug="permtest-en")
        page_en.title = "permtest EN"
        page_en.save_revision().publish()
        page_fr = MemberPage(title="permtest FR", slug="permtest-fr", user=self.user, owner=self.user)
        self.members_index.add_child(instance=page_fr)
        page_fr.save_revision().publish()

        group = grant_own_page_permissions(self.user)
        self.assertEqual(GroupPagePermission.objects.filter(group=group, page=page_en).count(), 5)
        self.assertEqual(GroupPagePermission.objects.filter(group=group, page=page_fr).count(), 5)


class OnboardingSignalGrantsPermissionsTest(TestCase):
    """The signal itself, end to end - deliberately does NOT touch the signal
    connection, since this is what exercises it. Mirrors the manual shell
    verification already done against a real registration."""

    def setUp(self):
        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)
        self.home = self.root_page.add_child(instance=HomePage(title="Home", slug="home"))
        self.members_index = MembersIndexPageFactory.create(title="Members", parent=self.home)

    def test_new_user_gets_own_page_permissions_automatically(self):
        user = User.objects.create_user(username="newmember", email="n@example.test", password="x")
        page = MemberPage.objects.filter(user=user).first()
        self.assertIsNotNone(page, "signal should have created a MemberPage")

        group = Group.objects.filter(name=member_own_group_name(user)).first()
        self.assertIsNotNone(group, "signal should have created the personal permission group")
        self.assertIn(group.name, user.groups.values_list("name", flat=True))
        self.assertEqual(GroupPagePermission.objects.filter(group=group, page=page).count(), 5)


class MiddlewareIgnoresPersonalGroupTest(TestCase):
    """D-064's own flagged gap: the exact-match check must not break once a
    member also carries their member-own-<pk> group. Signal disconnected in
    setUp for the same reason as GrantOwnPagePermissionsTest - we build the
    page and group state by hand here to control exactly what's being tested."""

    def setUp(self):
        post_save.disconnect(customuser_signals.user_registration_handler, sender=User)
        self.addCleanup(
            post_save.connect, customuser_signals.user_registration_handler, sender=User
        )

        self.root_page = BasePageFactory.create(title="Start", parent=None)
        SiteFactory.create(root_page=self.root_page)
        self.home = self.root_page.add_child(instance=HomePage(title="Home", slug="home"))
        self.members_index = MembersIndexPageFactory.create(title="Members", parent=self.home)
        self.user = User.objects.create_user(username="mwtest", email="m@example.test", password="x")
        page = MemberPage(title="mwtest", slug="mwtest", user=self.user, owner=self.user)
        self.members_index.add_child(instance=page)
        page.save_revision().publish()
        self.page = page

    def test_redirect_fires_with_members_plus_personal_group(self):
        members_group, _ = Group.objects.get_or_create(name="Members")
        self.user.groups.add(members_group)
        grant_own_page_permissions(self.user)  # adds member-own-<pk> too
        self.assertEqual(
            set(self.user.groups.values_list("name", flat=True)),
            {"Members", member_own_group_name(self.user)},
        )

        client = Client(HTTP_HOST="localhost")
        client.force_login(self.user)
        resp = client.get("/wt/cms/")
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp["Location"], f"/wt/cms/pages/{self.page.id}/")
