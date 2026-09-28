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
        ):
            group_names = {n.lower() for n in user.groups.values_list("name", flat=True)}
            if group_names == {"members"}:
                from main.pages.member import MemberPage
                from wagtail.models import Locale

                author_page = MemberPage.objects.filter(
                    user=user, locale=Locale.get_default()
                ).first() or MemberPage.objects.filter(user=user).first()

                if author_page:
                    return redirect(
                        reverse("wagtailadmin_explore", args=[author_page.id])
                    )

        return self.get_response(request)
