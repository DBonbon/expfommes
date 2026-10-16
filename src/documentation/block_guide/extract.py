# src/documentation/block_guide/extract.py
"""
Block Guide facts, read from the code: every first-generation block (a block a
person picks from a page's block list), which page types offer it, its fields,
and its limits. Deterministic; no database access.

A block is identified by its name in the StreamBlock (`teaser`, `paragraph`).
When the same name means different block classes on different pages, the id
gets the class name appended (`hero--HeroBlock`).
"""
import json

from django.apps import apps
from wagtail import blocks as wb
from wagtail.fields import StreamField
from wagtail.models import Page

STATE_VERSION = 1
NESTED_DEPTH = 2          # fields of fields are listed this deep

KIND_WORDS = [            # (block class name, reader word); first match on the class's MRO wins
    ("RichTextBlock", "rich text"),
    ("TextBlock", "text area"),
    ("URLBlock", "web address"),
    ("EmailBlock", "email address"),
    ("CharBlock", "text"),
    ("IntegerBlock", "number"),
    ("FloatBlock", "number"),
    ("DecimalBlock", "number"),
    ("BooleanBlock", "checkbox"),
    ("ChoiceBlock", "choice"),
    ("MultipleChoiceBlock", "choices"),
    ("DateTimeBlock", "date and time"),
    ("DateBlock", "date"),
    ("TimeBlock", "time"),
    ("ImageChooserBlock", "image"),
    ("DocumentChooserBlock", "document"),
    ("PageChooserBlock", "page"),
    ("SnippetChooserBlock", "item"),
    ("EmbedBlock", "embed address"),
    ("ListBlock", "list"),
    ("StreamBlock", "blocks"),
    ("StructBlock", "group of fields"),
]


def _class_path(obj):
    cls = type(obj)
    return f"{cls.__module__}.{cls.__qualname__}"


def kind(block):
    names = [c.__name__ for c in type(block).__mro__]
    for cls_name, word in KIND_WORDS:
        if cls_name in names:
            return word
    return "other"


def _help(block):
    text = getattr(block.meta, "help_text", None)
    if not text and getattr(block, "field", None) is not None:
        text = getattr(block.field, "help_text", None)
    return " ".join(str(text).split()) if text else None


def _required(block):
    try:
        return bool(block.required)
    except Exception:                     # some blocks compute it from a form field
        return False


def describe(block, depth=0):
    """Facts about one block (field), recursing into groups and lists."""
    facts = {"label": str(block.label) if block.label else None, "kind": kind(block),
             "class": _class_path(block), "required": _required(block)}
    help_text = _help(block)
    if help_text:
        facts["help_text"] = help_text
    choices = getattr(getattr(block, "field", None), "choices", None)
    if choices and facts["kind"] in ("choice", "choices"):
        facts["choices"] = [str(label) for value, label in choices if value not in ("", None)]
    max_length = getattr(getattr(block, "field", None), "max_length", None)
    if max_length:
        facts["max_length"] = max_length
    if depth >= NESTED_DEPTH:
        return facts
    if isinstance(block, wb.StructBlock):
        facts["fields"] = {name: describe(child, depth + 1) for name, child in block.child_blocks.items()}
    elif isinstance(block, wb.ListBlock):
        facts["item"] = describe(block.child_block, depth + 1)
        for bound in ("min_num", "max_num"):
            if getattr(block.meta, bound, None):
                facts[bound] = getattr(block.meta, bound)
    elif isinstance(block, wb.StreamBlock):
        facts["blocks"] = sorted(block.child_blocks)
    return facts


def stream_fields(app_label="main"):
    """[(page model, field name, StreamBlock)] for every concrete page model with StreamFields."""
    found = []
    for model in sorted(apps.get_app_config(app_label).get_models(), key=lambda m: m.__name__):
        if not issubclass(model, Page) or model._meta.abstract:
            continue
        for field in model._meta.local_fields:            # inherited fields are listed on their own model
            if isinstance(field, StreamField):
                found.append((model, field.name, field.stream_block))
    return found


def build_state(app_label="main"):
    blocks, classes_by_name = {}, {}
    for model, field_name, stream in stream_fields(app_label):
        for name, block in stream.child_blocks.items():
            classes_by_name.setdefault(name, set()).add(_class_path(block))
    for model, field_name, stream in stream_fields(app_label):
        counts = getattr(stream.meta, "block_counts", None) or {}
        page = f"{model._meta.app_label}.{model.__name__}"
        for name, block in stream.child_blocks.items():
            block_id = name if len(classes_by_name[name]) == 1 else f"{name}--{type(block).__name__}"
            entry = blocks.get(block_id)
            if entry is None:
                entry = describe(block)
                entry.update(name=name, group=str(block.meta.group) if block.meta.group else None,
                             icon=getattr(block.meta, "icon", None), used_by=[])
                blocks[block_id] = entry
            use = {"page": page, "page_name": str(model._meta.verbose_name), "field": field_name}
            limits = {k: v for k, v in (counts.get(name) or {}).items() if v}
            if limits:
                use["limits"] = limits
            entry["used_by"].append(use)
    for entry in blocks.values():
        entry["used_by"].sort(key=lambda u: (u["page_name"], u["field"]))
    return {"version": STATE_VERSION, "app": app_label, "blocks": dict(sorted(blocks.items()))}


def dump_state(state):
    return json.dumps(state, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


# ------------------------------------------------------------------ review list (Markdown)
def _field_line(name, facts, indent=""):
    bits = [facts["kind"]]
    if facts.get("required"):
        bits.append("required")
    if facts.get("max_length"):
        bits.append(f"up to {facts['max_length']} characters")
    if facts.get("choices"):
        bits.append("options: " + ", ".join(facts["choices"]))
    line = f"{indent}- **{facts.get('label') or name}** ({'; '.join(bits)})"
    if facts.get("help_text"):
        line += f": {facts['help_text']}"
    lines = [line]
    for child_name, child in (facts.get("fields") or {}).items():
        lines += _field_line(child_name, child, indent + "  ")
    if facts.get("item"):
        lines += _field_line("item", facts["item"], indent + "  ")
    return lines


def render_list(state):
    """A Markdown review list of every block, for deciding what the guide must explain."""
    blocks = state["blocks"]
    pages = sorted({u["page_name"] for b in blocks.values() for u in b["used_by"]})
    out = ["# Block list (generated)", "",
           f"_Generated by `python manage.py block_guide_state` for app `{state['app']}`. Do not edit by hand._", "",
           f"{len(blocks)} blocks offered on {len(pages)} page types.", "",
           "| Block | Group | Offered on |", "|---|---|---|"]
    for block_id, b in blocks.items():
        used = ", ".join(sorted({u["page_name"] for u in b["used_by"]}))
        out.append(f"| {b.get('label') or b['name']} (`{block_id}`) | {b.get('group') or '-'} | {used} |")
    out.append("")
    for block_id, b in blocks.items():
        out += [f"## {b.get('label') or b['name']} (`{block_id}`)", "",
                f"Kind: {b['kind']}. Group: {b.get('group') or '-'}."]
        if b.get("help_text"):
            out.append(f"Help text: {b['help_text']}")
        out.append("")
        out.append("Offered on: " + "; ".join(
            f"{u['page_name']} ({u['field']}"
            + (", " + ", ".join(f"{k.replace('_num', '')} {v}" for k, v in sorted(u['limits'].items())) if u.get('limits') else "")
            + ")" for u in b["used_by"]))
        out.append("")
        if b.get("fields"):
            out.append("Fields:")
            for name, facts in b["fields"].items():
                out += _field_line(name, facts)
            out.append("")
        elif b.get("item"):
            out.append("Each item:")
            out += _field_line("item", b["item"])
            out.append("")
    return "\n".join(out).rstrip() + "\n"
