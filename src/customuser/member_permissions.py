from django.contrib.auth.models import Group, Permission

OWN_GROUP_PREFIX = "member-own-"
OWN_PAGE_PERMISSIONS = [
    "add_page",
    "change_page",
    "publish_page",
    "lock_page",
    "unlock_page",
]


def own_group_name(user):
    return f"{OWN_GROUP_PREFIX}{user.pk}"


def grant_own_page_permissions(user):
    """Give the user page permissions on their own MemberPage(s) only,
    through a personal group. Safe to call repeatedly."""
    from main.pages.member import MemberPage
    from wagtail.models import GroupPagePermission, Locale

    locale = Locale.objects.filter(language_code=user.default_locale).first()
    if locale is not None:
        pages = list(MemberPage.objects.filter(user=user, locale=locale))
    else:
        pages = list(MemberPage.objects.filter(user=user))
    if not pages:
        return None

    group, _ = Group.objects.get_or_create(name=own_group_name(user))
    perms = list(
        Permission.objects.filter(
            content_type__app_label="wagtailcore",
            content_type__model="page",
            codename__in=OWN_PAGE_PERMISSIONS,
        )
    )
    for page in pages:
        for perm in perms:
            GroupPagePermission.objects.get_or_create(
                group=group, page_id=page.pk, permission=perm
            )
    user.groups.add(group)
    return group
