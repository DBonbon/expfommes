# src/nextjs/api.py
from typing import Dict, Union, cast

from django.conf import settings
from django.contrib.contenttypes.models import ContentType
from django.http import Http404, HttpResponseRedirect
from django.middleware import csrf as csrf_middleware
from django.shortcuts import get_object_or_404
from django.urls import path
from django.utils import translation
from django.utils.decorators import method_decorator
from django.utils.module_loading import import_string
from django.views import View
from django.views.decorators.csrf import csrf_protect
from rest_framework import serializers, status
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from wagtail.api.v2.router import WagtailAPIRouter
from wagtail.api.v2.views import BaseAPIViewSet, PagesAPIViewSet
from wagtail.contrib.redirects.middleware import get_redirect
from wagtail.contrib.redirects.models import Redirect
from wagtail.forms import PasswordViewRestrictionForm
from wagtail.models import Page, PageViewRestriction, Site
from wagtail.wagtail_hooks import require_wagtail_login
from wagtail_headless_preview.models import PagePreview
from wagtail.models import Locale

api_router = WagtailAPIRouter("nextjs")


class PageRelativeUrlListSerializer(serializers.Serializer):
    def to_representation(self, obj):
        return {
            "title": obj.title,
            "relative_url": obj.get_url(None),
        }


class PageRelativeUrlListAPIViewSet(PagesAPIViewSet):
    """Return all pages and their relative url"""

    def get_serializer(self, qs, many=True):
        return PageRelativeUrlListSerializer(qs, many=many)

    @classmethod
    def get_urlpatterns(cls):
        return [
            path("", cls.as_view({"get": "listing_view"}), name="listing"),
        ]


api_router.register_endpoint("page_relative_urls", PageRelativeUrlListAPIViewSet)


class PagePreviewAPIViewSet(BaseAPIViewSet):
    known_query_parameters = PagesAPIViewSet.known_query_parameters.union(
        ["content_type", "token"]
    )

    def listing_view(self, request):
        page = self.get_object()
        setattr(request, "is_preview", True)

        in_preview_panel = request.GET.get("in_preview_panel", None) == "true"
        setattr(request, "in_preview_panel", in_preview_panel)

        return page.serve(request)

    def get_object(self):
        content_type = self.request.GET.get("content_type")
        if not content_type:
            raise ValidationError({"content_type": "Missing value"})

        app_label, model = content_type.split(".")
        content_type = ContentType.objects.get(app_label=app_label, model=model)

        token = self.request.GET.get("token")
        if not token:
            raise ValidationError({"token": "Missing value"})

        page_preview = PagePreview.objects.get(
            content_type=content_type,
            token=token,
        )
        page = page_preview.as_page()
        if not page.pk:
            # fake primary key to stop API URL routing from complaining
            page.pk = 0

        return page

    @classmethod
    def get_urlpatterns(cls):
        return [
            path("", cls.as_view({"get": "listing_view"}), name="listing"),
        ]


api_router.register_endpoint("page_preview", PagePreviewAPIViewSet)


class PasswordProtectedPageViewSet(BaseAPIViewSet):
    known_query_parameters = BaseAPIViewSet.known_query_parameters.union(
        ["restriction_id", "page_id"]
    )

    @method_decorator(csrf_protect)
    def detail_view(self, request, page_view_restriction_id=None, page_id=None):
        restriction = get_object_or_404(
            PageViewRestriction, id=page_view_restriction_id
        )
        page = get_object_or_404(Page, id=page_id).specific

        post = request.data.copy()
        post["return_url"] = "/required_for_validation"

        form = PasswordViewRestrictionForm(post, instance=restriction)
        if not form.is_valid():
            return Response(status=status.HTTP_401_UNAUTHORIZED)

        restriction.mark_as_passed(request)

        data = page.get_component_data(
            {
                "request": request,
            }
        )
        return Response(data)

    @classmethod
    def get_urlpatterns(cls):
        return [
            path(
                "<int:page_view_restriction_id>/<int:page_id>/",
                cls.as_view({"post": "detail_view"}),
                name="detail_view",
            ),
        ]


api_router.register_endpoint("password_protected_page", PasswordProtectedPageViewSet)


class PageByPathAPIViewSet(BaseAPIViewSet):
    known_query_parameters = BaseAPIViewSet.known_query_parameters.union(["html_path"])

    def listing_view(self, request):
        page, args, kwargs = self.get_object()

        # Nav group redirect
        specific = page.specific
        if getattr(specific, 'is_nav_group', False):
            first_child = specific.get_children().live().public().first()
            if first_child and first_child.get_url():
                return Response({
                    "redirect": {
                        "destination": first_child.get_url(),
                        "is_permanent": False,
                    }
                })
            raise Http404

        if request.GET.get("host", None):
            request._wagtail_site = self.get_external_site_from_request(request)

        for restriction in page.get_view_restrictions():
            if not restriction.accept_request(request):
                if restriction.restriction_type == PageViewRestriction.PASSWORD:
                    return Response(
                        {
                            "component_name": "PasswordProtectedPage",
                            "component_props": {
                                "restriction_id": restriction.id,
                                "page_id": page.id,
                                "csrf_token": csrf_middleware.get_token(request),
                            },
                        }
                    )

                elif restriction.restriction_type in [
                    PageViewRestriction.LOGIN,
                    PageViewRestriction.GROUPS,
                ]:
                    site = Site.find_for_request(self.request)
                    resp = require_wagtail_login(next=page.relative_url(site, request))
                    return Response(
                        {
                            "redirect": {
                                "destination": resp.url,
                                "is_permanent": False,
                            }
                        }
                    )

        return page.serve(request, *args, **kwargs)

    def get_object(self):
        path = self.request.GET.get("html_path", None)
        if path is None:
            raise ValidationError({"html_path": "Missing value"})

        if not path.startswith("/"):
            path = "/" + path

        if self.request.GET.get("host", None):
            self.request._wagtail_site = self.get_external_site_from_request(
                self.request
            )

        site = Site.find_for_request(self.request)
        if not site:
            raise Http404

        root_page = site.root_page

        path_components = [component for component in path.split("/") if component]

        if getattr(settings, "WAGTAIL_I18N_ENABLED", False):
            language_from_path = translation.get_language_from_path(path)

            if language_from_path:
                path_components.remove(language_from_path)
                translated_root_page = (
                    root_page.get_translations(inclusive=True)
                    .filter(locale__language_code=language_from_path)
                    .first()
                )
                if not translated_root_page:
                    raise Http404

                root_page = translated_root_page

        page, args, kwargs = root_page.specific.route(self.request, path_components)
        return page, args, kwargs

    @classmethod
    def get_external_site_from_request(cls, request):
        from wagtail.models.sites import get_site_for_hostname
        from django.http.request import split_domain_port

        host = request.GET.get("host")
        hostname, port = split_domain_port(host)
        return get_site_for_hostname(hostname, port or 443)

    @classmethod
    def get_urlpatterns(cls):
        return [
            path("", cls.as_view({"get": "listing_view"}), name="listing"),
        ]


api_router.register_endpoint("page_by_path", PageByPathAPIViewSet)


class ExternalViewDataAPIViewSet(BaseAPIViewSet):
    view_register: Dict[str, Union[View, str]] = {
        "404": "main.views.page_not_found.PageNotFoundView",
    }

    def detail_view(self, request, pk):
        try:
            view_resource = self.view_register[pk]
        except KeyError:
            raise Http404

        if isinstance(view_resource, str):
            view_resource = import_string(view_resource)

        view_cls: View = cast(View, view_resource)

        view = view_cls.as_view()
        resp = view(request)

        if resp.status_code in [301, 302, 307]:
            redirect_resp = cast(HttpResponseRedirect, resp)
            return Response(
                {
                    "redirect": {
                        "destination": redirect_resp.url,
                        "is_permanent": redirect_resp.status_code == 301,
                    }
                }
            )

        resp.status_code = 200
        return resp

    @classmethod
    def get_urlpatterns(cls):
        return [
            path("<str:pk>/", cls.as_view({"get": "detail_view"}), name="detail"),
        ]


api_router.register_endpoint("external_view_data", ExternalViewDataAPIViewSet)


class RedirectSerializer(serializers.ModelSerializer):
    destination = serializers.CharField(source="link")

    class Meta:
        model = Redirect
        fields = ["old_path", "destination", "is_permanent"]


class RedirectByPathAPIViewSet(BaseAPIViewSet):
    known_query_parameters = BaseAPIViewSet.known_query_parameters.union(["html_path"])

    def detail_view(self, request):
        redirect = self.get_object()
        serializer = self.get_serializer(redirect, many=False)
        return Response(serializer.data)

    def get_object(self):
        path = self.request.GET.get("html_path", None)
        if path is None:
            raise ValidationError({"html_path": "Missing value"})

        if not path.startswith("/"):
            path = "/" + path

        path = Redirect.normalise_path(path)

        redirect = get_redirect(self.request, path)
        if not redirect:
            raise Http404
        return redirect

    def get_serializer(self, qs, many=True):
        return RedirectSerializer(qs, many=many)

    @classmethod
    def get_urlpatterns(cls):
        return [
            path("", cls.as_view({"get": "detail_view"}), name="detail"),
        ]


api_router.register_endpoint("redirect_by_path", RedirectByPathAPIViewSet)


# Helper function to get the display name from language_code
def get_language_name(language_code):
    for code, name in settings.WAGTAIL_CONTENT_LANGUAGES:
        if code == language_code:
            return name
    return language_code  # Fallback to language_code if not found

# Updated serializer to use language_name instead of display_name
class LocaleListSerializer(serializers.Serializer):
    language_code = serializers.CharField()
    language_name = serializers.SerializerMethodField()

    def get_language_name(self, obj):
        return get_language_name(obj.language_code)

# API ViewSet to list locales
class LocaleListAPIViewSet(BaseAPIViewSet):
    model = Locale  # Explicitly set the Locale model

    def listing_view(self, request):
        # Fetch locales using the Wagtail Locale model
        locales = Locale.objects.all()
        serializer = LocaleListSerializer(locales, many=True)
        return Response(serializer.data)

    @classmethod
    def get_urlpatterns(cls):
        return [
            path("", cls.as_view({"get": "listing_view"}), name="listing"),
        ]

# Register the endpoint
api_router.register_endpoint("locales", LocaleListAPIViewSet)


class AuthPageAPIViewSet(BaseAPIViewSet):
    """API endpoint for serving auth-related pages"""
    permission_classes = [AllowAny]
    
    def detail_view(self, request, route=None):
        """Serve the appropriate auth page based on the requested route"""
        if route == 'login':
            return Response({
                'componentName': 'LoginPage',
                'componentProps': {}
            })
        elif route == 'register':
            return Response({
                'componentName': 'RegisterPage',
                'componentProps': {}
            })
        elif route == 'profile':
            return Response({
                'componentName': 'ProfilePage',
                'componentProps': {}
            })
        else:
            raise Http404("Auth page not found")
    
    @classmethod
    def get_urlpatterns(cls):
        return [
            path("<str:route>/", cls.as_view({"get": "detail_view"}), name="detail"),
        ]

# Add this to register the endpoint (near the other api_router.register_endpoint calls)
api_router.register_endpoint("auth_page", AuthPageAPIViewSet)


class NavigationAPIViewSet(BaseAPIViewSet):
    known_query_parameters = BaseAPIViewSet.known_query_parameters.union(["locale"])

    def listing_view(self, request):
        locale = request.GET.get("locale")
        pages_qs = Page.objects.live().in_menu()

        if locale:
            pages_qs = pages_qs.filter(locale__language_code=locale)

        # Single query — no N+1
        pages = [p for p in pages_qs.order_by('path') if p.get_url()]

        in_menu_paths = {p.path for p in pages}
        page_map = {}
        roots = []

        for page in pages:
            parent_path = page.path[:-(Page.steplen)]
            parent_in_menu = parent_path in in_menu_paths

            item = {
                "title": page.title,
                "url": page.get_url(),
                "is_nav_group": getattr(page.specific, 'is_nav_group', False),
                "children": [],
            }

            page_map[page.pk] = item

            parent_page = next(
                (p for p in reversed(pages[:pages.index(page)])
                if page.path.startswith(p.path) and page.depth == p.depth + 1),
                None
            )

            if parent_page and parent_page.pk in page_map:
                page_map[parent_page.pk]["children"].append(item)
            elif not parent_in_menu:
                roots.append(item)

        home = next((r for r in roots if r["children"]), None)
        return Response({"items": home["children"] if home else roots})

    @classmethod
    def get_urlpatterns(cls):
        return [
            path("", cls.as_view({"get": "listing_view"}), name="listing"),
        ]


api_router.register_endpoint("navigation", NavigationAPIViewSet)


class FooterAPIViewSet(BaseAPIViewSet):
    known_query_parameters = BaseAPIViewSet.known_query_parameters.union(["locale"])

    def listing_view(self, request):
        from main.snippets.footer import FooterMenu

        footer = FooterMenu.objects.first()
        if not footer:
            return Response({"columns": []})

        locale_code = request.GET.get("locale")
        columns = []

        for block in footer.columns:
            if block.block_type != "column":
                continue

            links = []
            for link_block in block.value["links"]:
                if link_block.block_type != "link":
                    continue
                link_value = link_block.value
                final_url = None

                if link_value.get("url"):
                    final_url = link_value["url"]
                elif link_value.get("page"):
                    try:
                        page = link_value["page"]
                        # respect locale if provided
                        if locale_code:
                            from wagtail.models import Locale
                            locale = Locale.objects.filter(
                                language_code=locale_code
                            ).first()
                            if locale:
                                translated = page.get_translations(
                                    inclusive=True
                                ).filter(locale=locale).first()
                                if translated:
                                    page = translated
                        final_url = page.get_url()
                    except Exception:
                        pass

                if not final_url:
                    continue

                links.append({
                    "label": link_value.get("label", ""),
                    "url": final_url,
                    "icon": link_value.get("icon") or None,
                })

            columns.append({
                "heading": block.value.get("heading", ""),
                "links": links,
            })

        return Response({
            "columns": columns,
            "copyright": footer.copyright
        })

    @classmethod
    def get_urlpatterns(cls):
        return [
            path("", cls.as_view({"get": "listing_view"}), name="listing"),
        ]


api_router.register_endpoint("footer", FooterAPIViewSet)


class TopicGraphAPIViewSet(BaseAPIViewSet):
    """Expose all topic relationships for graph visualization"""

    def listing_view(self, request):
        from main.snippets.topic_graph import TopicRelationship, RelationshipScope
        from main.snippets.topic_graph_serializers import (
            TopicRelationshipSerializer,
            RelationshipScopeSerializer,
        )
        relationships = TopicRelationship.objects.select_related(
            'from_topic', 'to_topic', 'scope'
        ).all()
        scopes = RelationshipScope.objects.all()
        return Response({
            "relationships": TopicRelationshipSerializer(relationships, many=True).data,
            "scopes": RelationshipScopeSerializer(scopes, many=True).data,
        })

    @classmethod
    def get_urlpatterns(cls):
        return [
            path("", cls.as_view({"get": "listing_view"}), name="listing"),
        ]

api_router.register_endpoint("topic_graph", TopicGraphAPIViewSet)

class TaxonomyAPIViewSet(BaseAPIViewSet):
    """Expose all taxonomy groups with their items"""

    def listing_view(self, request):
        from main.taxonomy import TaxonomyGroup
        from main.taxonomy_serializers import TaxonomyGroupSerializer

        groups = TaxonomyGroup.objects.prefetch_related('items').all()
        serializer = TaxonomyGroupSerializer(groups, many=True)
        return Response({"groups": serializer.data})

    @classmethod
    def get_urlpatterns(cls):
        return [
            path("", cls.as_view({"get": "listing_view"}), name="listing"),
        ]

api_router.register_endpoint("taxonomy", TaxonomyAPIViewSet)