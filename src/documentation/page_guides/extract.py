# src/documentation/page_guides/extract.py
"""Extraction of the administrator-facing editing surface of one page model."""
import weakref
from pathlib import Path

from django import forms
from django.apps import apps
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.exceptions import FieldDoesNotExist
from django.db.models import signals as model_signals
from django.db.models.fields import NOT_PROVIDED
from django.utils import translation
from wagtail import signals as wagtail_signals
from wagtail.admin.panels import (
    FieldPanel,
    FieldRowPanel,
    HelpPanel,
    InlinePanel,
    MultiFieldPanel,
    ObjectList,
    PanelGroup,
    TabbedInterface,
)
from wagtail.documents.models import AbstractDocument
from wagtail.fields import StreamField
from wagtail.images.models import AbstractImage
from wagtail.models import Page

SCHEMA_VERSION = 1
STANDARD_PANELS = {TabbedInterface, ObjectList, MultiFieldPanel, FieldRowPanel,
                   FieldPanel, InlinePanel, HelpPanel, PanelGroup}
SIGNALS = {
    "pre_save": model_signals.pre_save,
    "post_save": model_signals.post_save,
    "pre_delete": model_signals.pre_delete,
    "post_delete": model_signals.post_delete,
    "page_published": wagtail_signals.page_published,
    "page_unpublished": wagtail_signals.page_unpublished,
}
SRC_ROOT = Path(__file__).resolve().parents[2]  # src/


class ExtractionError(Exception):
    pass


# --------------------------------------------------------------------------- helpers
def _dotted(obj):
    cls = obj if isinstance(obj, type) else type(obj)
    return f"{cls.__module__}.{cls.__qualname__}"


def _text(value):
    return str(value) if value not in (None, "") else None


def _help(value):
    """Help text with insignificant whitespace collapsed; wording is never changed."""
    text = _text(value)
    return " ".join(text.split()) if text else None


def _project_module_prefixes():
    """Top-level packages of apps living under src/ (i.e. Fommes code, not third party)."""
    prefixes = set()
    for config in apps.get_app_configs():
        try:
            if Path(config.path).resolve().is_relative_to(SRC_ROOT):
                prefixes.add(config.name.split(".")[0])
        except (OSError, ValueError):
            continue
    return prefixes


def _project_override(cls, method, prefixes):
    """Dotted path of the Fommes class defining `method` first in the MRO, else None."""
    for klass in cls.__mro__:
        if method in vars(klass):
            if klass.__module__.split(".")[0] in prefixes:
                return f"{_dotted(klass)}.{method}"
            return None  # first definition is framework/third-party code
    return None


def _relation_kind(target):
    if issubclass(target, Page):
        return "page"
    if issubclass(target, AbstractImage):
        return "image"
    if issubclass(target, AbstractDocument):
        return "document"
    if target is get_user_model():
        return "user"
    try:
        from taggit.models import TagBase
        if issubclass(target, TagBase):
            return "tag"
    except ImportError:
        pass
    try:
        from wagtail.snippets.models import get_snippet_models
        if target in get_snippet_models():
            return "snippet"
    except ImportError:
        pass
    return "model"


def _default(model_field):
    default = getattr(model_field, "default", NOT_PROVIDED)
    if default is NOT_PROVIDED:
        return None
    if callable(default):
        return f"callable:{getattr(default, '__name__', repr(default))}"
    return default if isinstance(default, (bool, int, float, str)) else str(default)


def _sender_receivers(signal, model, prefixes):
    """Fommes-defined receivers connected specifically for this model (sender=model). Presence only."""
    try:
        found = []
        for entry in signal.receivers:
            lookup_key, receiver = entry[0], entry[1]
            if lookup_key[1] != id(model):
                continue
            if isinstance(receiver, weakref.ReferenceType):
                receiver = receiver()
            if receiver is not None and receiver.__module__.split(".")[0] in prefixes:
                found.append(f"{receiver.__module__}.{getattr(receiver, '__qualname__', repr(receiver))}")
        return sorted(found)
    except Exception:  # Django's internal receiver structure changed: report, don't guess
        return "unavailable"


# --------------------------------------------------------------------------- panels
def _panel_type(panel, parent_is_tabs):
    if isinstance(panel, TabbedInterface):
        return "tabs"
    if isinstance(panel, ObjectList) and parent_is_tabs:
        return "tab"
    if isinstance(panel, FieldRowPanel):
        return "row"
    if isinstance(panel, InlinePanel):
        return "inline"
    if isinstance(panel, HelpPanel):
        return "help"
    if isinstance(panel, FieldPanel):
        return "field"
    if isinstance(panel, PanelGroup):
        return "group"
    return "custom"


class _Walker:
    """
    Walks one editing surface: a page (form = page admin form) or an inline child
    (form = the inline formset's form). `catalog_relations` is empty for inline
    children, whose relations the Page Catalog does not inventory.
    """

    def __init__(self, model, form_class, catalog_relations=frozenset()):
        self.model = model
        self.form_class = form_class
        self.form_fields = form_class.base_fields
        self.formsets = getattr(form_class, "formsets", None) or {}
        self.catalog_relations = set(catalog_relations)
        self.fields = []
        self.inlines = []

    def walk(self, panel, location=(), parent_is_tabs=False):
        kind = _panel_type(panel, parent_is_tabs)
        node = {"type": kind}
        if type(panel) not in STANDARD_PANELS:
            node["panel_class"] = _dotted(panel)
            template = getattr(getattr(type(panel), "BoundPanel", None), "template_name", None)
            if template:
                node["template"] = template
        if getattr(panel, "permission", None):
            node["permission"] = panel.permission
        field_name = getattr(panel, "field_name", None)

        if kind in ("field", "custom") and field_name:
            node["field"] = field_name
            self.fields.append(self.field_facts(field_name, panel, location))
            return node
        if kind == "inline":
            node["relation"] = panel.relation_name
            self.inlines.append(self.inline_facts(panel, location))
            return node
        if kind == "help":
            node["content"] = _text(getattr(panel, "content", None))
            return node

        heading = _text(getattr(panel, "heading", None))
        if heading:
            node["heading"] = heading
        children = getattr(panel, "children", None)
        if children:
            here = location + (heading,) if heading and kind != "tabs" else location
            node["children"] = [self.walk(c, here, parent_is_tabs=(kind == "tabs")) for c in children]
        return node

    def field_facts(self, name, panel, location):
        form_field = self.form_fields.get(name)
        facts = {"name": name, "location": list(location)}
        try:
            model_field = self.model._meta.get_field(name)
        except FieldDoesNotExist:
            model_field = None

        if form_field is None:
            facts["in_admin_form"] = False
        else:
            facts.update({
                "label": _text(form_field.label) or (_text(model_field.verbose_name).capitalize()
                                                     if model_field is not None else None),
                "required": bool(form_field.required),
                "help_text": _help(getattr(panel, "help_text", None)) or _help(form_field.help_text),
                "form_field": type(form_field).__name__,
                "widget": type(form_field.widget).__name__,
                "read_only": bool(getattr(panel, "read_only", False)),
            })
            if getattr(form_field, "max_length", None):
                facts["max_length"] = form_field.max_length
            if isinstance(form_field, forms.ChoiceField) and not isinstance(form_field, forms.ModelChoiceField):
                facts["choices"] = [[str(k), str(v)] for k, v in form_field.choices
                                    if not isinstance(v, (list, tuple))]

        if model_field is not None:
            facts["model_field"] = type(model_field).__name__
            default = _default(model_field)
            if default is not None:
                facts["default"] = default
            if isinstance(model_field, StreamField):
                facts["streamfield"] = self.stream_facts(model_field)
            elif model_field.is_relation and getattr(model_field, "related_model", None):
                facts["relation"] = self.relation_facts(name, model_field)
        return facts

    def relation_facts(self, name, model_field):
        target = model_field.related_model
        rel = {
            "kind": _relation_kind(target),
            "cardinality": "many" if model_field.many_to_many else "single",
        }
        key = f"{name}->{target._meta.label}"
        if key in self.catalog_relations:
            rel["page_catalog_relation"] = key  # target owned by the Page Catalog
        else:
            rel["target"] = target._meta.label  # not in the Page Catalog inventory
        return rel

    @staticmethod
    def stream_facts(model_field):
        block = model_field.stream_block
        meta = block.meta
        return {
            "stream_block": _dotted(block),
            "collapsed": bool(getattr(meta, "collapsed", False)),
            "min_num": getattr(meta, "min_num", None),
            "max_num": getattr(meta, "max_num", None),
            "block_counts": {k: dict(v) for k, v in (getattr(meta, "block_counts", None) or {}).items()},
            "blocks": [
                {"name": name, "block_class": _dotted(child),
                 "label": _text(child.label), "group": _text(getattr(child.meta, "group", None))}
                for name, child in block.child_blocks.items()
            ],
        }

    def inline_facts(self, panel, location):
        facts = {
            "relation": panel.relation_name,
            "location": list(location),
            "child_model": panel.db_field.related_model._meta.label,
            "label": _text(getattr(panel, "label", None)) or _text(getattr(panel, "heading", None)),
            "min_num": getattr(panel, "min_num", None),
            "max_num": getattr(panel, "max_num", None),
        }
        formset_class = self.formsets.get(panel.relation_name)
        if formset_class is None:  # the admin form has no formset for this inline
            facts["in_admin_form"] = False
            return facts
        child = _Walker(panel.db_field.related_model, formset_class.form)
        # child_edit_handler is a synthetic MultiFieldPanel wrapper: walk its children so
        # child locations are relative to the inline row itself.
        interface = [child.walk(c) for c in panel.child_edit_handler.children]
        placed = {f["name"] for f in child.fields}
        facts.update({
            "can_order": bool(getattr(formset_class, "can_order", False)),
            "can_delete": bool(getattr(formset_class, "can_delete", False)),
            "interface": interface,
            "fields": child.fields,
            "inlines": child.inlines,                       # nested inlines, same shape
            "form_fields_outside_panels": sorted(set(child.form_fields) - placed),
        })
        return facts


# --------------------------------------------------------------------------- entry point
def extract_page_guide(model, catalog_state):
    label = model._meta.label
    if not (isinstance(model, type) and issubclass(model, Page)):
        raise ExtractionError(f"{label} is not a Wagtail page model.")
    catalog_entry = (catalog_state.get("pages") or {}).get(label)
    if catalog_entry is None:
        raise ExtractionError(f"{label} is not in the Page Catalog state; run check_page_catalog first.")

    prefixes = _project_module_prefixes()
    with translation.override(settings.LANGUAGE_CODE):
        handler = model.get_edit_handler()
        form_class = handler.get_form_class()
        walker = _Walker(model, form_class,
                         set(catalog_entry["structure"]["page_relations"])
                         | set(catalog_entry["capabilities"]["supporting_relations"]))
        root = walker.walk(handler)
        tabs = root.get("children", []) if root["type"] == "tabs" else [root]

        placed = {f["name"] for f in walker.fields}
        page_core = {f.name for f in Page._meta.get_fields()}
        own_fields = [
            f.name for f in model._meta.get_fields()
            if getattr(f, "concrete", False) and not f.auto_created and f.name not in page_core
            and getattr(f, "editable", True)
        ]
        receivers = {name: _sender_receivers(sig, model, prefixes) for name, sig in SIGNALS.items()}

        return {
            "model": label,
            "class_name": model.__name__,
            "verbose_name": str(model._meta.verbose_name),
            "page_catalog": {"fingerprint": catalog_entry["fingerprint"]},
            "edit_handler": {
                "resolved_by": f"{_dotted(model)}.get_edit_handler",
                "base_form_class": _dotted(model.base_form_class),
            },
            "interface": tabs,
            "fields": walker.fields,
            "inlines": walker.inlines,
            "form_fields_outside_panels": sorted(set(form_class.base_fields) - placed),
            "model_fields_not_in_admin_form": sorted(set(own_fields) - set(form_class.base_fields)),
            "validation": {
                "custom_form_clean": _project_override(form_class, "clean", prefixes),
                "custom_form_init": _project_override(form_class, "__init__", prefixes),
                "custom_model_clean": _project_override(model, "clean", prefixes),
                "custom_model_full_clean": _project_override(model, "full_clean", prefixes),
            },
            "automatic_behaviour": {
                "custom_model_save": _project_override(model, "save", prefixes),
                "signal_receivers": {k: v for k, v in receivers.items() if v},
            },
        }
