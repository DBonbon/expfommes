# src/documentation/management/commands/seed_guide_scenes.py
import datetime
import json
import secrets

from django.apps import apps
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.db.models.signals import post_save
from django.utils import timezone
from django.utils.text import slugify
from wagtail.models import Page

from documentation.screens import spec as shots

MEMBER_PAGE_MODEL = "main.MemberPage"
EXIT_FAILED = 1


class Command(BaseCommand):
    """
    Build one scene of demo content for the guide screenshots. LOCAL ONLY.

        manage.py seed_guide_scenes articles   # wipe the guide member's pages, build scene "articles"
        manage.py seed_guide_scenes --reset    # only wipe
        manage.py seed_guide_scenes --list

    Accounts come from screens/shots.yaml and are created on first run:
      - a member account is created like a real sign-up (its member page,
        Members group and own-page permissions come from customuser/signals.py);
      - a superuser account is created with that sign-up handler switched off.
    Passwords are generated once into screens/local/accounts.json (git-ignored),
    where capture.py reads them. Everything a scene creates lives beneath the
    scene account's own member page; nothing else on the site is touched.
    Page ids are written to screens/local/scene-ids.json for capture.py.
    Refuses to run unless DEBUG is on.
    """

    help = "Build demo content for guide screenshots (local only)."

    def add_arguments(self, parser):
        parser.add_argument("scene", nargs="?", help="Scene name from shots.yaml.")
        parser.add_argument("--reset", action="store_true", help="Only remove the demo pages.")
        parser.add_argument("--list", action="store_true", help="List scenes and exit.")

    def handle(self, *args, **options):
        if not settings.DEBUG:
            raise CommandError("seed_guide_scenes runs on a local site only (DEBUG is off).", returncode=EXIT_FAILED)
        spec = shots.load()
        errors = shots.validate(spec)
        if errors:
            raise CommandError("shots.yaml problems:\n  " + "\n  ".join(errors), returncode=EXIT_FAILED)
        if options["list"]:
            for name in spec["scenes"]:
                self.stdout.write(f"{name}: {len(spec['scenes'][name].get('pages') or [])} page entries")
            return
        name = options["scene"]
        if not options["reset"] and name not in spec["scenes"]:
            raise CommandError(f"Name a scene: {', '.join(spec['scenes']) or '(none defined)'}", returncode=EXIT_FAILED)

        users = self.ensure_accounts(spec)
        scene_accounts = {s.get("account") for s in spec["scenes"].values()}
        with transaction.atomic():
            for account in sorted(scene_accounts):
                removed = self.wipe(self.member_page(users[account], account))
                self.stdout.write(f"Removed {removed} demo page(s) beneath the member page of {users[account].username}.")
            if options["reset"]:
                ids = {}
            else:
                ids = self.build(spec, name, users)
        shots.LOCAL_DIR.mkdir(exist_ok=True)
        (shots.LOCAL_DIR / "scene-ids.json").write_text(
            json.dumps({"scene": None if options["reset"] else name, "pages": ids}, indent=2), encoding="utf-8")
        if not options["reset"]:
            built = Page.objects.get(id=ids["member"]).get_descendants().count()
            self.stdout.write(f"Scene {name}: {built} page(s) built. Page ids in screens/local/scene-ids.json.")

    # ---------------------------------------------------------------- accounts
    def ensure_accounts(self, spec):
        User = get_user_model()
        path = shots.LOCAL_DIR / "accounts.json"
        stored = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        users = {}
        for name, acc in spec["accounts"].items():
            entry = stored.setdefault(name, {})
            entry.setdefault("password", secrets.token_urlsafe(18))
            user = User.objects.filter(username=acc["username"]).first()
            if user is None:
                email = acc.get("email") or f"{acc['username']}@example.invalid"
                fields = {"username": acc["username"], "email": email,
                          "first_name": acc.get("first_name", ""), "last_name": acc.get("last_name", "")}
                if acc.get("superuser"):
                    user = self._create_without_signup_handler(User, fields, entry["password"])
                else:
                    user = User.objects.create_user(password=entry["password"], **fields)
                self.stdout.write(f"Created account {acc['username']}.")
            else:
                user.set_password(entry["password"])
                user.first_name = acc.get("first_name", user.first_name)
                user.last_name = acc.get("last_name", user.last_name)
                user.save()
            entry["username"] = user.username
            entry["login"] = getattr(user, User.USERNAME_FIELD)
            users[name] = user
        shots.LOCAL_DIR.mkdir(exist_ok=True)
        path.write_text(json.dumps(stored, indent=2), encoding="utf-8")
        return users

    def _create_without_signup_handler(self, User, fields, password):
        """A guide admin needs no member page, Members group or welcome email."""
        handler = None
        try:
            from customuser.signals import user_registration_handler as handler
        except ImportError:
            pass
        if handler:
            post_save.disconnect(handler, sender=User)
        try:
            return User.objects.create_superuser(password=password, **fields)
        finally:
            if handler:
                post_save.connect(handler, sender=User)

    def member_page(self, user, account):
        model = apps.get_model(MEMBER_PAGE_MODEL)
        page = model.objects.filter(user=user).first()
        if page is None:
            raise CommandError(f"Account {account} ({user.username}) has no member page; scenes need a "
                               "member account (not a superuser).", returncode=EXIT_FAILED)
        return page

    # ---------------------------------------------------------------- pages
    def wipe(self, member_page):
        descendants = member_page.get_descendants()
        ids = list(descendants.values_list("id", flat=True))
        Page.objects.filter(alias_of_id__in=ids).exclude(id__in=ids).delete()
        for child in member_page.get_children():
            child.delete()
        return len(ids)

    def build(self, spec, name, users):
        scene = spec["scenes"][name]
        user = users[scene["account"]]
        member = self.member_page(user, scene["account"]).specific
        ids = {"member": member.id}
        pages = {"member": member}

        for scene_name in shots.scene_order(spec, name):
            current = spec["scenes"][scene_name]
            if current.get("member_page"):
                self.update_member_page(member, current["member_page"], pages, user)
            for entry in current.get("pages") or []:
                if "copy_of" in entry:
                    source = pages[entry["copy_of"]]
                    parent = pages[entry.get("parent")] if entry.get("parent") else source.get_parent()
                    for copy in entry["copies"]:
                        page = self.copy(source, parent, copy, pages, user)
                        if copy.get("key"):
                            pages[copy["key"]] = page
                            ids[copy["key"]] = page.id
                    continue
                page = self.create(entry, pages[entry.get("parent", "member")], pages, user)
                pages[entry["key"]] = page
                ids[entry["key"]] = page.id
        return ids

    def _values(self, model, fields, pages):
        """
        Field values from YAML, converted by the model field itself (dates,
        numbers, choices...). "@key", or a list of them, means that scene page.
        """
        values = {}
        for name, value in (fields or {}).items():
            if isinstance(value, str) and value.startswith("@"):
                values[name] = pages[value[1:]]
                continue
            if isinstance(value, list) and value and all(isinstance(v, str) and v.startswith("@") for v in value):
                values[name] = [pages[v[1:]] for v in value]
                continue
            field = model._meta.get_field(name)
            if not field.is_relation:
                value = field.to_python(value)
                if isinstance(value, datetime.datetime) and settings.USE_TZ and timezone.is_naive(value):
                    value = timezone.make_aware(value)
            values[name] = value
        return values

    def _publish(self, page, live, user):
        revision = page.save_revision(user=user)
        if live:
            revision.publish(user=user, skip_permission_checks=True)
        return page

    def create(self, entry, parent, pages, user):
        model = apps.get_model(entry["type"])
        live = entry.get("live", True)
        page = model(title=entry["title"], slug=entry.get("slug") or slugify(entry["title"]),
                     owner=user, live=live)
        for field, value in self._values(model, entry.get("fields"), pages).items():
            setattr(page, field, value)
        parent.add_child(instance=page)
        return self._publish(page, live, user)

    def copy(self, source, parent, item, pages, user):
        attrs = {"title": item["title"], "slug": item.get("slug") or slugify(item["title"])}
        attrs.update(self._values(source.specific_class, item.get("fields"), pages))
        live = item.get("live", source.live)
        page = source.copy(to=parent, update_attrs=attrs, keep_live=live, user=user, copy_revisions=False).specific
        if live and page.has_unpublished_changes:          # the copy's changed title/date: publish them too
            page.get_latest_revision().publish(user=user, skip_permission_checks=True)
        return page

    def update_member_page(self, member, settings_, pages, user):
        if settings_.get("title"):
            member.title = settings_["title"]
        for field, value in self._values(member.specific_class, settings_.get("fields"), pages).items():
            setattr(member, field, value)
        member.save()
        self._publish(member, True, user)
