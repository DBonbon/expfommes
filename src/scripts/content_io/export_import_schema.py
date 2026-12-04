# Generates the import contract for import_pages.py straight from the live page models, so it cannot go stale:
#   import_schema.json       machine-readable: envelope rules, shared fields, every page type (fields, blocks, parents)
#   import_dictionary.md     the human/AI-readable field guide to hand to the content project
#   import_template.json     an empty payload plus one example node per page type
#   import_targets.json      snapshot of existing pages (ids, types, parents) = the valid parent_id / reference targets
#   import_schema_changes.txt what changed since the previous schema (written only when something changed)
#
# Run from the Django root (stdin script, like import_pages.py):
#   [SCHEMA_OUT=dir] [RULES_FILE=path] [TARGETS=0] [CHECK=1] python manage.py shell < scripts/content_io/export_import_schema.py
#
#   SCHEMA_OUT  output folder (default scripts/import_schema). Holds the committed copy of all generated files.
#   RULES_FILE  hand-written conditional rules (default <SCHEMA_OUT>/import_schema_rules.json); checked for drift.
#   TARGETS=0   skip the page snapshot (it reads every page; run it on the environment the JSON will be imported into).
#   CHECK=1     write nothing; report whether the committed schema still matches the code (exit code 1 if not).

import datetime
import hashlib
import json
import os
import sys

from django.apps import apps
from django.contrib.contenttypes.fields import GenericRelation
from django.db.models import ForeignKey, ManyToManyField, OneToOneField
from modelcluster.fields import ParentalKey
from taggit.models import TaggedItemBase
from wagtail import blocks
from wagtail.fields import RichTextField, StreamField
from wagtail.models import Page

APP_LABEL = "main"
OUT_DIR = os.getenv("SCHEMA_OUT", "scripts/import_schema")
RULES_FILE = os.getenv("RULES_FILE", os.path.join(OUT_DIR, "import_schema_rules.json"))
CHECK = os.getenv("CHECK", "0") == "1"
TARGETS = os.getenv("TARGETS", "1") == "1"

# Page types that are not content to import (created by code / by signals).
EXCLUDE_MODELS = {
    "BasePage", "DirectoryPage", "LoginPage", "RegisterPage", "ProfilePage", "EmailVerificationPage",
    "PasswordResetPage", "PasswordResetConfirmPage", "VerificationSentPage",
}
# Wagtail's own page fields that a JSON node may set (everything else on Page is managed by Wagtail).
CORE_FIELDS = ["title", "slug", "seo_title", "search_description", "show_in_menus"]
# Attributes copied into the targets snapshot when a page type has them.
TARGET_EXTRAS = ["tier", "code", "number", "decision_type", "record_type", "is_constitutional_level", "status"]
# Keys that do not change what a JSON file must look like; ignored by the fingerprint.
NON_SHAPE_KEYS = {"help_text", "verbose_name", "label", "purpose", "note", "docs"}

ENVELOPE_MD = """\
## How the import file works

The file is one JSON object: `{"pages": [...], "relationships": [...]}`.

**Page node**

| key | meaning |
|---|---|
| `model` | the page type name, exactly as listed below (for example `DomainPage`) |
| `action` | `create` or `update` |
| `client_key` | your own unique label for this node. Needed only if another node refers to it |
| `parent_id` | `create` only: id of an existing page to place the new page under |
| `parent_ref` | `create` only: `client_key` of an EARLIER node in the same file. Give exactly one of `parent_id` / `parent_ref` |
| `page_id` | `update` only: id of the existing page. An update never moves a page, so it carries no parent |
| `fields` | the page's fields, by the names in the field tables below |
| `footnotes` | optional, page types that support footnotes only: the page's footnotes (rule 12) |

**Rules**

1. A parent must come before its children in the file.
2. A page type may only be created under the parent types listed for it, and some types allow only a limited number of pages (shown per type).
3. A foreign-key field takes one id or `client_key`; a many-to-many field takes a list of them. A `client_key` can only point to a page defined in the same file. Ids must belong to an existing page of the right type, and must meet any filter shown in the field's description.
4. Fields marked **automated** (not editable, or not in the admin form) are filled by the system. Do not supply them. Numbers and references are assigned when a page is first published, so do not put numbers in titles.
5. A stream field is a list of blocks: `{"type": "<block name>", "value": ...}`. Only the block names shown for that field are valid. Inside a stream field, a page chooser needs the id of an existing page; a `client_key` does not work there.
6. A rich text field takes HTML; plain text is wrapped in `<p>` for you. Inside stream blocks, rich text must already be HTML.
7. Dates are `YYYY-MM-DD`; date-times are ISO 8601.
8. An update changes only the fields you give, starting from the newest draft of the page.
9. The file does not say whether pages are published. Everything arrives as a draft unless the import is run with publishing switched on.
10. Where a page type has conditional requirements (shown per type), the import checks them when publishing.
11. Formatting: only the formatting listed for a rich-text field or block is kept. Anything else is removed the next time an editor saves the page in the admin. `<strong>` and `<em>` are accepted and stored as `<b>` and `<i>`.
12. Footnotes (only for page types marked "supports footnotes" below): the page node carries `"footnotes": [{"key": "fn1", "text": "<p>Reference text</p>"}]`, and the text of a stream rich-text block cites one with `<footnote id="fn1"></footnote>`. The import creates the footnotes, replaces each key by a real id and numbers the labels. The same key may be cited more than once. Every footnote must be cited in a stream block (the body), and every citation must have a footnote. Footnotes cannot be cited in a plain rich-text field such as a summary, and `[^1]`-style markers are shown as plain text. On an update, the footnotes you list are added to the page; existing ones are kept.
13. Not supported in this file: inline child items (shown per type as "not supported"), tags, and image / document / snippet records that do not exist yet.
"""


# ---------------------------------------------------------------- helpers

def json_default(o):
    return str(o)


def strip_shape(obj):
    if isinstance(obj, dict):
        return {k: strip_shape(v) for k, v in obj.items() if k not in NON_SHAPE_KEYS}
    if isinstance(obj, list):
        return [strip_shape(v) for v in obj]
    return obj


def fingerprint(*parts):
    blob = json.dumps(strip_shape(list(parts)), sort_keys=True, default=json_default)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:16]


def flat_choices(choices):
    out = []
    try:
        for value, label in choices:
            if isinstance(label, (list, tuple)):
                out.extend(v for v, _ in label if v != "")
            elif value != "":
                out.append(value)
    except Exception:
        return None
    return out


def page_models():
    found = []
    for m in apps.get_app_config(APP_LABEL).get_models():
        if issubclass(m, Page) and m is not Page and not m._meta.abstract and not m._meta.proxy \
                and m.__name__ not in EXCLUDE_MODELS:
            found.append(m)
    return sorted(found, key=lambda m: m.__name__)


# ---------------------------------------------------------------- blocks

BLOCK_KINDS = [
    (blocks.TextBlock, "text"), (blocks.CharBlock, "string"), (blocks.URLBlock, "url"),
    (blocks.EmailBlock, "email"), (blocks.IntegerBlock, "integer"), (blocks.FloatBlock, "number"),
    (blocks.DecimalBlock, "decimal"), (blocks.BooleanBlock, "boolean"), (blocks.DateBlock, "date"),
    (blocks.DateTimeBlock, "datetime"), (blocks.TimeBlock, "time"), (blocks.RawHTMLBlock, "html"),
    (blocks.RegexBlock, "string"), (blocks.StaticBlock, "static"),
]


def describe_block(block, depth=0):
    d = {"block_class": type(block).__name__}
    if depth > 8:
        d["kind"] = "too_deep"
        return d
    help_text = getattr(block.meta, "help_text", "")
    if help_text:
        d["help_text"] = str(help_text)
    required = getattr(block, "required", None)
    if required is not None:
        d["required"] = bool(required)

    if isinstance(block, blocks.StreamBlock):
        d["kind"] = "stream"
        d["blocks"] = {n: describe_block(b, depth + 1) for n, b in block.child_blocks.items()}
        for attr in ("min_num", "max_num"):
            v = getattr(block.meta, attr, None)
            if v is not None:
                d[attr] = v
    elif isinstance(block, blocks.StructBlock):
        d["kind"] = "struct"
        d["fields"] = {n: describe_block(b, depth + 1) for n, b in block.child_blocks.items()}
    elif isinstance(block, blocks.ListBlock):
        d["kind"] = "list"
        d["item"] = describe_block(block.child_block, depth + 1)
    elif isinstance(block, blocks.RichTextBlock):
        d["kind"] = "richtext"
        if getattr(block, "features", None):
            d["features"] = list(block.features)
        try:
            from wagtail_footnotes.blocks import RichTextBlockWithFootnotes
            if isinstance(block, RichTextBlockWithFootnotes):
                d["footnotes"] = True
        except ImportError:
            pass
    elif isinstance(block, blocks.ChoiceBlock):
        d["kind"] = "choice"
        d["choices"] = flat_choices(block.field.choices)
    elif isinstance(block, blocks.PageChooserBlock):
        d["kind"] = "page"
        try:
            d["target"] = sorted(m.__name__ for m in block.target_models)
        except Exception:
            d["target"] = ["Page"]
    elif isinstance(block, blocks.ChooserBlock):
        d["kind"] = "chooser"
        try:
            d["target"] = [block.target_model.__name__]
        except Exception:
            d["target"] = []
    else:
        d["kind"] = next((k for cls, k in BLOCK_KINDS if isinstance(block, cls)), type(block).__name__.lower())
        max_length = getattr(getattr(block, "field", None), "max_length", None)
        if max_length:
            d["max_length"] = max_length
    return d


def sample_block(d):
    k = d.get("kind")
    if k == "stream":
        name, child = next(iter(d["blocks"].items()), (None, None))
        return [] if name is None else [{"type": name, "value": sample_block(child)}]
    if k == "struct":
        return {n: sample_block(c) for n, c in d["fields"].items()}
    if k == "list":
        return [sample_block(d["item"])]
    if k == "richtext":
        return "<p>text</p>"
    if k == "choice":
        return (d.get("choices") or ["<choice>"])[0]
    if k == "page":
        return f"<id of an existing {' / '.join(d.get('target') or ['page'])}>"
    if k == "chooser":
        return f"<id of an existing {' / '.join(d.get('target') or ['record'])}>"
    if k == "boolean":
        return False
    return f"<{k}>"


# ---------------------------------------------------------------- fields

def describe_field(field, admin_names=None):
    cls = type(field).__name__
    d = {"name": field.name, "django_type": cls}
    if cls in ("TaggableManager", "ClusterTaggableManager"):
        d.update(kind="tags", required=False, supported=False, note="Tags are not supported by the import.")
        return d
    if isinstance(field, StreamField):
        d["kind"] = "stream"
        d["structure"] = describe_block(field.stream_block)
    elif isinstance(field, RichTextField):
        d["kind"] = "richtext"
        if getattr(field, "features", None):
            d["features"] = list(field.features)
    elif isinstance(field, (ForeignKey, OneToOneField)):
        d["kind"] = "fk"
    elif isinstance(field, ManyToManyField):
        d["kind"] = "m2m"
    else:
        internal = field.get_internal_type()
        d["kind"] = {
            "BooleanField": "boolean", "NullBooleanField": "boolean", "JSONField": "json",
            "IntegerField": "integer", "PositiveIntegerField": "integer", "SmallIntegerField": "integer",
            "PositiveSmallIntegerField": "integer", "BigIntegerField": "integer", "FloatField": "number",
            "DecimalField": "decimal", "DateField": "date", "DateTimeField": "datetime", "TimeField": "time",
            "TextField": "text", "URLField": "url", "EmailField": "email",
        }.get(internal, "string")

    d["required"] = bool(field.editable and not field.blank and not field.has_default())
    d["editable"] = bool(field.editable)
    if field.editable and admin_names is not None:
        d["in_admin_form"] = field.name in admin_names
    if field.has_default():
        try:
            default = field.get_default()
            if isinstance(default, (datetime.date, datetime.datetime)):
                d["default"] = "(current date/time when the page is created)"   # a "now" default would change on every run
            elif default is not None and default != "":
                d["default"] = default
        except Exception:
            pass
    if getattr(field, "choices", None):
        d["choices"] = flat_choices(field.choices)
    if getattr(field, "max_length", None):
        d["max_length"] = field.max_length
    if field.help_text:
        d["help_text"] = str(field.help_text)
    d["verbose_name"] = str(field.verbose_name)

    if d["kind"] in ("fk", "m2m"):
        target = field.related_model
        d["target"] = target.__name__
        d["target_is_page"] = issubclass(target, Page)
        limit = field.remote_field.limit_choices_to
        if limit:
            d["limit_choices_to"] = limit if isinstance(limit, dict) else str(limit)
    return d


def own_fields(model_cls):
    for f in model_cls._meta.get_fields():
        if f.auto_created or not hasattr(f, "get_internal_type") or isinstance(f, GenericRelation):
            continue
        if f.model is Page:
            continue
        if isinstance(f, OneToOneField) and f.remote_field.parent_link:
            continue
        yield f


def admin_field_names(model_cls):
    try:
        return set(model_cls.get_edit_handler().get_form_class().base_fields.keys())
    except Exception:
        return None


def inline_children(model_cls):
    out = []
    for rel in model_cls._meta.related_objects:
        if isinstance(rel.field, ParentalKey) and not issubclass(rel.related_model, TaggedItemBase) \
                and not rel.related_model._meta.app_label.startswith(("wagtail", "taggit")):
            out.append({"accessor": rel.get_accessor_name(), "item_type": rel.related_model.__name__,
                        "supported": False, "note": "Inline child items are not supported by the import."})
    return out


def _has_footnote_block(desc):
    if desc.get("footnotes"):
        return True
    children = list(desc.get("blocks", {}).values()) + list(desc.get("fields", {}).values())
    if desc.get("item"):
        children.append(desc["item"])
    return any(_has_footnote_block(c) for c in children)


def describe_model(model_cls):
    admin_names = admin_field_names(model_cls)
    fields = [describe_field(f, admin_names) for f in own_fields(model_cls)]
    parents = sorted(m.__name__ for m in model_cls.allowed_parent_page_models())
    children = sorted(m.__name__ for m in model_cls.allowed_subpage_models())
    doc = (model_cls.__doc__ or "").strip().split("\n")[0]
    if doc.startswith(model_cls.__name__ + "("):
        doc = ""
    supports_footnotes = any(
        fd["kind"] == "stream" and _has_footnote_block(fd["structure"]) for fd in fields)
    d = {
        "model": model_cls.__name__,
        "supports_footnotes": supports_footnotes,
        "verbose_name": str(model_cls._meta.verbose_name),
        "purpose": doc,
        "parent_page_types": parents,
        "subpage_types": children,
        "fields": fields,
        "inline_children": inline_children(model_cls),
    }
    if model_cls.max_count is not None:
        d["max_count"] = model_cls.max_count
    if model_cls.max_count_per_parent is not None:
        d["max_count_per_parent"] = model_cls.max_count_per_parent
    return d


def core_fields():
    out = []
    for name in CORE_FIELDS:
        d = describe_field(Page._meta.get_field(name))
        if name == "slug":
            d["note"] = "Unique among the pages with the same parent: lowercase letters, numbers and hyphens."
        out.append(d)
    return out


# ---------------------------------------------------------------- rules (hand-written, drift-checked)

def load_rules(models_by_name, common_names):
    rules, problems = {}, []
    if not os.path.exists(RULES_FILE):
        return rules, [f"rules file not found: {RULES_FILE} (conditional requirements will be missing)"]
    with open(RULES_FILE, encoding="utf-8") as f:
        raw = json.load(f)
    for model_name, items in raw.items():
        if model_name.startswith("_"):
            continue
        model = models_by_name.get(model_name)
        if model is None:
            problems.append(f"rule for '{model_name}': no such importable page type any more")
            continue
        names = {fd["name"] for fd in model["fields"]} | common_names
        for rule in items:
            refs = [rule.get("field")] + [rule.get(k, {}).get("field") for k in ("required_when", "required_unless")]
            for ref in refs:
                if ref and ref not in names:
                    problems.append(f"rule for {model_name}: field '{ref}' does not exist (rule: {rule.get('field')})")
        rules[model_name] = items
    return rules, problems


def rule_text(rule):
    cond = rule.get("required_when") or rule.get("required_unless")
    word = "when" if rule.get("required_when") else "unless"
    parts = []
    for op, label in (("equals", "is"), ("not_equals", "is not"), ("in", "is one of"), ("not_in", "is not one of")):
        if op in cond:
            value = cond[op]
            parts.append(f"{label} {json.dumps(value) if not isinstance(value, list) else ', '.join(map(str, value))}")
    text = f"`{rule['field']}` is required {word} `{cond['field']}` " + " and ".join(parts)
    return text + (f". {rule['note']}" if rule.get("note") else ".")


# ---------------------------------------------------------------- markdown

def type_text(d):
    k = d["kind"]
    if k in ("string", "text", "url", "email"):
        base = {"string": "text", "text": "long text", "url": "URL", "email": "email address"}[k]
        base = base + (f", max {d['max_length']} characters" if d.get("max_length") else "")
    elif k == "richtext":
        base = "rich text (HTML; plain text is wrapped in `<p>`)"
        if d.get("features"):
            base += ". Allowed formatting: " + features_text(d["features"])
    elif k == "boolean":
        base = "`true` / `false`"
    elif k in ("integer", "number", "decimal"):
        base = "number" if k != "integer" else "whole number"
    elif k in ("date", "datetime", "time"):
        base = {"date": "date `YYYY-MM-DD`", "datetime": "ISO 8601 date-time", "time": "time `HH:MM`"}[k]
    elif k == "json":
        base = "JSON value (list or object)"
    elif k == "fk":
        base = f"id or `client_key` of a {d['target']}" if d.get("target_is_page") else f"id of an existing {d['target']}"
    elif k == "m2m":
        base = (f"list of ids / `client_key`s of {d['target']}" if d.get("target_is_page")
                else f"list of ids of existing {d['target']}")
    elif k == "stream":
        base = "list of blocks (see block structure below)"
    elif k == "tags":
        base = "tags — not supported"
    else:
        base = k
    if d.get("choices"):
        base += ". One of: " + ", ".join(f"`{c}`" for c in d["choices"])
    return base


def field_note(d):
    notes = []
    if not d.get("editable", True):
        notes.append("**automated** — do not supply")
    elif d.get("in_admin_form") is False and not d.get("required"):
        notes.append("**probably automated** — not in the admin form; leave it out unless you were told to set it")
    if d.get("limit_choices_to"):
        notes.append(f"target must match {json.dumps(d['limit_choices_to'], default=json_default)}")
    if d.get("default") is not None:
        notes.append(f"default: `{json.dumps(d['default'], default=json_default)}`")
    if d.get("note"):
        notes.append(d["note"])
    if d.get("help_text"):
        notes.append(d["help_text"].replace("\n", " ").replace("|", "/"))
    return "; ".join(notes)


FEATURE_HTML = {
    "h1": "<h1>", "h2": "<h2>", "h3": "<h3>", "h4": "<h4>", "h5": "<h5>", "h6": "<h6>",
    "bold": "<b> / <strong>", "italic": "<i> / <em>", "link": "<a href>", "ul": "<ul><li>", "ol": "<ol><li>",
    "superscript": "<sup>", "subscript": "<sub>", "blockquote": "<blockquote>", "hr": "<hr>", "code": "<code>",
    "strikethrough": "<s>", "underscore": "underline", "footnotes": "<footnote id=\"key\"></footnote> (see rule 12)",
}


def features_text(features):
    return ", ".join(f"`{FEATURE_HTML.get(f, f)}`" for f in features)


def block_md(name, d, indent=0):
    pad = "  " * indent
    k = d["kind"]
    bits = [f"`{name}` — {k}"]
    if d.get("required") is False:
        bits.append("optional")
    if k == "choice":
        bits.append("one of " + ", ".join(f"`{c}`" for c in d.get("choices") or []))
    if k in ("page", "chooser"):
        bits.append("id of an existing " + " / ".join(d.get("target") or ["page" if k == "page" else "record"]))
    if k == "richtext":
        bits.append("HTML")
        if d.get("features"):
            bits.append("allowed formatting: " + features_text(d["features"]))
        if d.get("footnotes"):
            bits.append("supports footnotes")
    if d.get("max_length"):
        bits.append(f"max {d['max_length']} characters")
    if d.get("help_text"):
        bits.append(d["help_text"].replace("\n", " "))
    lines = [f"{pad}- " + "; ".join(bits)]
    if k == "stream":
        lines += [l for n, c in d["blocks"].items() for l in block_md(n, c, indent + 1)]
    elif k == "struct":
        lines += [l for n, c in d["fields"].items() for l in block_md(n, c, indent + 1)]
    elif k == "list":
        lines += block_md("(each item)", d["item"], indent + 1)
    return lines


def field_table(fields):
    rows = ["| field | required | type | notes |", "|---|---|---|---|"]
    ordered = sorted(fields, key=lambda d: (not d.get("required", False), d["name"]))
    for d in ordered:
        req = "**yes**" if d.get("required") else "no"
        rows.append(f"| `{d['name']}` | {req} | {type_text(d)} | {field_note(d)} |")
    return rows


def build_markdown(schema):
    out = [f"# Import dictionary", "",
           f"Generated from the code on {schema['generated_at']} — schema `{schema['fingerprint']}`. "
           f"Do not edit by hand: regenerate it.", "", ENVELOPE_MD, "",
           "## Fields every page type has", ""]
    out += field_table(schema["common_fields"]) + [""]
    out += ["## Page types", "", "| page type | what it is | can be created under |", "|---|---|---|"]
    for m in schema["models"]:
        out.append(f"| [{m['model']}](#{m['model'].lower()}) | {m['verbose_name']} | {', '.join(m['parent_page_types']) or '—'} |")
    out.append("")
    for m in schema["models"]:
        out += [f"## {m['model']}", ""]
        if m["purpose"]:
            out += [m["purpose"], ""]
        out += [f"- Label in the admin: {m['verbose_name']}",
                f"- Can be created under: {', '.join(m['parent_page_types']) or 'nothing'}",
                f"- Can contain: {', '.join(m['subpage_types']) or 'nothing (leaf)'}"]
        if m.get("supports_footnotes"):
            out.append("- Supports footnotes (rule 12)")
        if "max_count" in m:
            out.append(f"- At most {m['max_count']} page(s) of this type on the whole site")
        if "max_count_per_parent" in m:
            out.append(f"- At most {m['max_count_per_parent']} page(s) of this type under one parent")
        out.append("")
        if m["fields"]:
            out += field_table(m["fields"]) + [""]
        for rule in m.get("rules", []):
            out.append(f"- **Conditional requirement:** {rule_text(rule)}")
        for ic in m["inline_children"]:
            out.append(f"- **Not supported:** inline items `{ic['accessor']}` ({ic['item_type']}) cannot be set from the import file.")
        if m.get("rules") or m["inline_children"]:
            out.append("")
        for f in m["fields"]:
            if f["kind"] == "stream":
                out += [f"**Block structure of `{f['name']}`**", ""] + block_md(f["name"], f["structure"]) + [""]
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- template, targets, diff

def build_template(schema):
    templates = {}
    for m in schema["models"]:
        fields = {"title": "<title>", "slug": "<slug>"}
        def offered(fd):
            return fd.get("editable", True) and fd["kind"] != "tags" and not (
                fd.get("in_admin_form") is False and not fd.get("required"))

        optional = [fd["name"] for fd in schema["common_fields"] if fd["name"] not in ("title", "slug") and offered(fd)]
        for fd in m["fields"]:
            if not offered(fd):
                continue
            if fd.get("required"):
                if fd["kind"] == "stream":
                    fields[fd["name"]] = sample_block(fd["structure"])
                elif fd.get("choices"):
                    fields[fd["name"]] = fd["choices"][0]
                elif fd["kind"] == "m2m":
                    fields[fd["name"]] = [f"<id or client_key of a {fd['target']}>"]
                elif fd["kind"] == "fk":
                    fields[fd["name"]] = f"<id or client_key of a {fd['target']}>"
                elif fd["kind"] == "boolean":
                    fields[fd["name"]] = False
                else:
                    fields[fd["name"]] = f"<{fd['kind']}>"
            else:
                optional.append(fd["name"])
        parent = {"parent_id": f"<id of an existing page; allowed: {', '.join(m['parent_page_types'])}>"}
        templates[m["model"]] = {
            "client_key": f"<unique_key_for_{m['model']}>",
            "model": m["model"],
            "action": "create",
            **parent,
            "fields": fields,
            **({"footnotes": [], "_footnotes_help": "Optional. Each item: {\"key\": \"fn1\", \"text\": \"<p>Reference</p>\"}; "
                "cite it in a body block as <footnote id=\"fn1\"></footnote>. See rule 12 of the dictionary."}
               if m.get("supports_footnotes") else {}),
            "_optional_fields": sorted(optional),
            "_conditional_requirements": [rule_text(r) for r in m.get("rules", [])],
        }
    return {
        "_schema_fingerprint": schema["fingerprint"],
        "_how_to": "Fill 'pages' with nodes copied from 'templates' (one per page). Keys starting with _ are help only. "
                   "Read import_dictionary.md for every field.",
        "pages": [],
        "relationships": [],
        "templates": templates,
    }


def build_targets():
    pages = list(Page.objects.specific().order_by("path"))
    id_by_path = {p.path: p.pk for p in pages}
    out = []
    for p in pages:
        row = {
            "id": p.pk, "type": type(p).__name__, "title": p.title, "slug": p.slug,
            "parent_id": id_by_path.get(p.path[:-4]) if p.depth > 1 else None,
            "depth": p.depth, "live": p.live,
            "locale": p.locale.language_code if p.locale_id else None, "url_path": p.url_path,
        }
        for attr in TARGET_EXTRAS:
            if hasattr(p, attr) and not callable(getattr(p, attr)):
                value = getattr(p, attr)
                if isinstance(value, (str, int, bool)) or value is None:
                    row[attr] = value
        out.append(row)
    return {"generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
            "note": "Valid parent_id / reference targets in THIS environment. Ids differ between environments.",
            "pages": out}


def index_fields(schema):
    idx = {("*", f["name"]): f for f in schema.get("common_fields", [])}
    for m in schema.get("models", []):
        for f in m["fields"]:
            idx[(m["model"], f["name"])] = f
    return idx


def diff_schemas(old, new):
    lines = []
    old_models = {m["model"]: m for m in old.get("models", [])}
    new_models = {m["model"]: m for m in new["models"]}
    for name in sorted(set(new_models) - set(old_models)):
        lines.append(f"+ page type added: {name}")
    for name in sorted(set(old_models) - set(new_models)):
        lines.append(f"- page type removed: {name}  (JSON nodes using it will fail)")
    old_idx, new_idx = index_fields(old), index_fields(new)
    for key in sorted(set(new_idx) - set(old_idx)):
        if key[0] in old_models or key[0] == "*":
            lines.append(f"+ field added: {key[0]}.{key[1]}" + (" (REQUIRED)" if new_idx[key].get("required") else ""))
    for key in sorted(set(old_idx) - set(new_idx)):
        if key[0] in new_models or key[0] == "*":
            lines.append(f"- field removed: {key[0]}.{key[1]}  (remove it from the JSON)")
    for key in sorted(set(old_idx) & set(new_idx)):
        a, b = strip_shape(old_idx[key]), strip_shape(new_idx[key])
        if a != b:
            changed = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
            lines.append(f"~ field changed: {key[0]}.{key[1]}  ({', '.join(changed)})")
    for name in sorted(set(old_models) & set(new_models)):
        for attr in ("parent_page_types", "subpage_types", "max_count", "max_count_per_parent"):
            if old_models[name].get(attr) != new_models[name].get(attr):
                lines.append(f"~ {name}.{attr}: {old_models[name].get(attr)} -> {new_models[name].get(attr)}")
        if strip_shape(old_models[name].get("rules")) != strip_shape(new_models[name].get("rules")):
            lines.append(f"~ {name}: conditional requirements changed")
    return lines


# ---------------------------------------------------------------- main

def build_schema():
    models = []
    for m in page_models():
        try:
            models.append(describe_model(m))
        except Exception as exc:
            raise RuntimeError(f"could not describe page type {m.__name__}: {type(exc).__name__}: {exc}") from exc
    core = core_fields()

    # Fields identical on every page type (for example the SEO fields from BasePage) are listed once.
    counts = {}
    for m in models:
        for fd in m["fields"]:
            counts.setdefault(fd["name"], []).append(json.dumps(strip_shape(fd), sort_keys=True, default=json_default))
    common_names = {n for n, defs in counts.items() if len(defs) == len(models) and len(set(defs)) == 1} if models else set()
    common = core + [fd for fd in models[0]["fields"] if fd["name"] in common_names] if models else core
    for m in models:
        m["fields"] = [fd for fd in m["fields"] if fd["name"] not in common_names]

    by_name = {m["model"]: m for m in models}
    rules, problems = load_rules(by_name, {fd["name"] for fd in common})
    for name, items in rules.items():
        by_name[name]["rules"] = items

    schema = {
        "generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "app": APP_LABEL,
        "common_fields": common,
        "models": models,
    }
    schema["fingerprint"] = fingerprint(schema["common_fields"], schema["models"], ENVELOPE_MD)
    return schema, problems


def read_json(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_file(name, content):
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, name), "w", encoding="utf-8") as f:
        f.write(content)


def run():
    schema, problems = build_schema()
    old = read_json(os.path.join(OUT_DIR, "import_schema.json"))
    changes = diff_schemas(old, schema) if old else ["(no previous schema — first generation)"]
    changed = old is None or old.get("fingerprint") != schema["fingerprint"]

    print(f"Page types: {len(schema['models'])} | shared fields: {len(schema['common_fields'])} | fingerprint {schema['fingerprint']}")
    for p in problems:
        print(f"  RULE DRIFT: {p}")
    if CHECK:
        if changed or problems:
            print("CHECK FAILED — the committed schema no longer matches the code:" if changed else "CHECK FAILED — rules drift:")
            for line in changes if changed else []:
                print("  " + line)
            sys.exit(1)
        print("CHECK OK — the committed schema matches the code.")
        return

    write_file("import_schema.json", json.dumps(schema, indent=2, ensure_ascii=False, default=json_default) + "\n")
    write_file("import_dictionary.md", build_markdown(schema))
    write_file("import_template.json", json.dumps(build_template(schema), indent=2, ensure_ascii=False, default=json_default) + "\n")
    if TARGETS:
        targets = build_targets()
        write_file("import_targets.json", json.dumps(targets, indent=2, ensure_ascii=False, default=json_default) + "\n")
        print(f"Targets snapshot: {len(targets['pages'])} pages")
    if changed:
        stamp = f"{datetime.datetime.now():%Y-%m-%d %H:%M} — schema {old['fingerprint'] if old else '-'} -> {schema['fingerprint']}"
        write_file("import_schema_changes.txt", stamp + "\n" + "\n".join(changes) + "\n")
        print("Changes since the previous schema:")
        for line in changes:
            print("  " + line)
    else:
        print("No change in the import shape since the previous schema.")
    print(f"Written to {OUT_DIR}/")


run()
