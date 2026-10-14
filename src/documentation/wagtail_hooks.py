"""
src/documentation/wagtail_hooks.py

Registers the Administrator Guide as its own section, reachable from the
Wagtail admin sidebar but opening as a standalone page in a new tab — the
same pattern Wagtail itself uses for "Help -> Editor Guide" (see
wagtail/admin/wagtail_hooks.py upstream: MenuItem(..., attrs={"target":
"_blank", "rel": "noreferrer"}, ...)).

Auto-discovered by Wagtail because it's a wagtail_hooks.py inside an
installed app; this does NOT touch teki/wagtail_hooks.py.

URL ordering matters: the specific paths (images/, section/<key>/,
shared/<slug>/, wagtail/<slug>/) must come before the catch-all "<slug>/" pattern, or
Django would try to match "wagtail" itself as a Page Guide slug.

Routing note: since these are registered via register_admin_urls, they
inherit whatever prefix the project mounts wagtailadmin_urls under (this
project uses "wt/cms/", not the Wagtail default "/admin/") automatically —
nothing here needs to know that prefix.
"""
from django.urls import path, reverse_lazy
from wagtail import hooks
from wagtail.admin.menu import MenuItem

from documentation import admin_views


@hooks.register("register_admin_urls")
def register_documentation_urls():
    return [
        path("documentation/", admin_views.guide_index_view, name="documentation_guide_index"),
        path("documentation/images/", admin_views.doc_images_view, name="documentation_images"),
        path("documentation/section/<slug:key>/", admin_views.section_view, name="documentation_section"),
        path("documentation/story/<slug:slug>/", admin_views.story_detail_view, name="documentation_story_detail"),
        path("documentation/shared/<slug:slug>/", admin_views.shared_detail_view, name="documentation_shared_detail"),
        path("documentation/wagtail/<slug:slug>/", admin_views.wagtail_detail_view, name="documentation_wagtail_detail"),
        path("documentation/<slug:slug>/", admin_views.guide_detail_view, name="documentation_guide_detail"),
    ]


@hooks.register("register_admin_menu_item")
def register_documentation_menu_item():
    return MenuItem(
        "Admin Guide",
        reverse_lazy("documentation_guide_index"),
        icon_name="doc-full",
        order=10000,
        attrs={"target": "_blank", "rel": "noreferrer"},
    )
