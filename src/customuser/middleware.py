# src/customuser/middleware.py
from django.urls import reverse
from django.shortcuts import redirect


class RedirectMembersToOwnPageMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        user = getattr(request, "user", None)
        if (
            user
            and user.is_authenticated
            and not user.is_superuser
            and request.method == "GET"
            and request.path == reverse("wagtailadmin_home")
            and not request.GET.get("dashboard")
        ):
            group_names = {n.lower() for n in user.groups.values_list("name", flat=True)}
            # a member-own-<pk> group (D-065) carries this user's own page
            # permissions, not an extra role - it must not count against the
            # "plain Members" check, or every member with one stops being
            # redirected the moment D-065's grant runs for them.
            non_personal = {n for n in group_names if not n.startswith("member-own-")}
            if non_personal == {"members"}:
                from main.pages.member import MemberPage
                from wagtail.models import Locale

                author_page = MemberPage.objects.filter(
                    user=user, locale=Locale.get_default()
                ).first() or MemberPage.objects.filter(user=user).first()

                # redirect once per login session; later visits to the
                # admin home show the dashboard
                if author_page and not request.session.get("member_home_redirected"):
                    request.session["member_home_redirected"] = True
                    return redirect(
                        reverse("wagtailadmin_explore", args=[author_page.id])
                    )

        return self.get_response(request)
