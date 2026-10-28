# src/main/pages/base.py
# .src/main/pages/base.py
from typing import Any, Dict, List, Optional, Tuple, Type, Union
from django.db import models
from django.http import Http404, HttpResponse, JsonResponse
from django.http.request import HttpRequest
from django.shortcuts import redirect
from django.core.exceptions import ValidationError
from django.utils.module_loading import import_string
from django.utils.translation import gettext_lazy as _
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.serializers import Serializer
from wagtail.models import Page, PageManager
from wagtail.admin.panels import FieldPanel
from ..mixins import EnhancedPanelMixin, SeoMixin
from main.forms import BasePageForm


class PageKind(models.TextChoices):
    HOME = "home", "Home"
    HUB = "hub", "Hub"
    CONTENT = "content", "Content"
    LISTING = "listing", "Listing"
    DETAIL = "detail", "Detail"
    DOCS = "docs", "Docs"
    SEARCH = "search", "Search"
    FORM = "form", "Form"
    DASHBOARD = "dashboard", "Dashboard"
    UTILITY = "utility", "Utility"
    ERROR = "error", "Error"


class BasePage(EnhancedPanelMixin, SeoMixin, Page):
    is_creatable = False
    show_in_menus_default = True
    is_sidebar_root = False

    is_nav_group = models.BooleanField(
        default=False,
        help_text="⚠️ If enabled, this page acts as a navigation grouping node only. You should not add content to it. The page redirects to its first live child."
    )

    base_form_class = BasePageForm

    PAGE_KIND = ""  # set per page model in code; copied to page_kind on save
    page_kind = models.CharField(max_length=20, choices=PageKind.choices, blank=True, default="", editable=False)

    extra_panels: List[Tuple[str, str]] = []
    serializer_class = "main.pages.BasePageSerializer"
    objects: PageManager

    settings_panels = Page.settings_panels + [
        FieldPanel("show_in_menus"),
        FieldPanel("is_nav_group"),
    ]

    def save(self, *args, **kwargs):
        self.page_kind = self.PAGE_KIND
        super().save(*args, **kwargs)

    def __init__(self, *args, **kwargs):
        self.template = "pages/empty.html"
        self.component_name = self.__class__.__name__
        super().__init__(*args, **kwargs)

    def serve(self, request: HttpRequest, *args, **kwargs) -> HttpResponse:
        is_preview = getattr(request, "is_preview", False)
        setattr(request, "is_preview", is_preview)
        json = self.get_component_data({"request": request})
        response_cls: Union[Type[Response], Type[JsonResponse]] = (
            Response if isinstance(request, Request) else JsonResponse
        )
        return response_cls(json)

    def get_component_data(
        self,
        context: Optional[Dict],
        component_name: Optional[str] = None,
        serializer_cls: Optional[Union[str, Type[Serializer]]] = None,
    ) -> Dict[str, Any]:
        return {
            "component_name": component_name or self.component_name,
            "component_props": self.to_dict(context, serializer_cls=serializer_cls),
        }

    def to_dict(
        self,
        context: Optional[Dict],
        serializer_cls: Optional[Union[str, Type[Serializer]]] = None,
    ) -> Dict[str, Any]:
        context = context or {}
        dict_serializer_cls: Optional[Type[Serializer]]
        if serializer_cls:
            if isinstance(serializer_cls, str):
                dict_serializer_cls = import_string(serializer_cls)
            else:
                dict_serializer_cls = serializer_cls
        else:
            dict_serializer_cls = self.get_serializer_class()
        if not dict_serializer_cls:
            raise Exception("Serializer not found")
        serializer = dict_serializer_cls(self, context=context)
        return serializer.data

    def get_serializer_class(self) -> Type[Serializer]:
        cls: Type[Serializer]
        if isinstance(self.serializer_class, str):
            cls = import_string(self.serializer_class)
        else:
            cls = self.serializer_class
        return cls

    # ----------------------------------------
    # Sidebar Resolution
    # ----------------------------------------

    def resolve_sidebar_root(self):
        if getattr(self, "is_sidebar_root", False):
            return self
        for ancestor in self.get_ancestors().specific().order_by("-depth"):
            if getattr(ancestor, "is_sidebar_root", False):
                return ancestor
        return None

    # ----------------------------------------
    # Validation
    # ----------------------------------------

    def clean(self):
        super().clean()
        parent = self.get_parent()
        if parent:
            dupes = parent.get_children().filter(
                title__iexact=self.title, locale=self.locale,
            )
            if self.pk:
                dupes = dupes.exclude(pk=self.pk)
            if dupes.exists():
                raise ValidationError(
                    {"title": _("A page with this title already exists under this parent.")}
                )