# src/teki/urls.py
import typing

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import URLPattern, URLResolver, include, path, re_path
from django.views import defaults as default_views
from wagtail import urls as wagtail_urls
from wagtail.admin import urls as wagtailadmin_urls
from wagtail.contrib.sitemaps.views import sitemap
from wagtail.documents import urls as wagtaildocs_urls
from wagtailautocomplete.urls.admin import urlpatterns as autocomplete_admin_urls

from main.views.error_500 import error_500_view
from main.views.page_not_found import PageNotFoundView
from nextjs.api import api_router
from django.conf.urls.i18n import i18n_patterns
from wagtail_footnotes import urls as footnotes_urls
from main.views.explorer_nav import explorer_nav

handler404 = PageNotFoundView.as_view()
handler500 = error_500_view

URL = typing.Union[URLPattern, URLResolver]
URLList = typing.List[URL]

urlpatterns: URLList = []

if settings.DEBUG:
    urlpatterns += [
        path(
            "wt/400/",
            default_views.bad_request,
            kwargs={"exception": Exception("Bad Request!")},
        ),  # NOQA
        path(
            "wt/403/",
            default_views.permission_denied,
            kwargs={"exception": Exception("Permission Denied")},
        ),  # NOQA
        path(
            "wt/404/", handler404, kwargs={"exception": Exception("Page not Found")}
        ),  # NOQA
        path(
            "wt/500/", handler500, kwargs={"exception": Exception("Internal error")}
        ),  # NOQA
    ]

    if "debug_toolbar" in settings.INSTALLED_APPS:
        import debug_toolbar

        urlpatterns += [path("wt/__debug__/", include(debug_toolbar.urls))]


def trigger_error(request):
    division_by_zero = 1 / 0  # NOQA: F841


def health_check(request):
    from django.http import HttpResponse

    return HttpResponse("Its alive")

urlpatterns += [
    path("wt/sentry-debug/", trigger_error),
    path(settings.ADMIN_URL, admin.site.urls),
    path("wt/api/nextjs/v1/", api_router.urls),
    path("wt/cms/explorer-nav/", explorer_nav, name='wagtailadmin_explorer_nav'),
    path("wt/cms/autocomplete/", include(autocomplete_admin_urls)),
    path("wt/cms/", include(wagtailadmin_urls)),
    path("wt/documents/", include(wagtaildocs_urls)),
    path("wt/sitemap.xml", sitemap, name="sitemap"),
    path("wt/health-check/", health_check, name="health_check"),
    path("footnotes/", include(footnotes_urls)),
    path("wt/api/auth/", include("customuser.urls")),
    path("wt/accounts/", include("allauth.urls")),
]

urlpatterns += i18n_patterns(
#path("search/", search_views.search, name="search"),
    re_path(r"", include(wagtail_urls)),
)

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
