# Bulk page importer: creates/updates Wagtail pages (and relation rows) from a JSON file.
#
# Run from the Django root (manage.py shell takes no script arguments, so settings come from env vars):
#   [COMMIT=1] [PUBLISH=1] [IMPORT_FILE=path.json] [IMPORT_OUT=log.txt] python manage.py shell < scripts/content_io/import_pages.py
#
#   COMMIT=1      apply the changes. Without it the whole run is rolled back (dry run).
#   PUBLISH=1     publish the created/updated pages. Without it they are saved as draft revisions only.
#   IMPORT_FILE   JSON payload (default scripts/import.json, relative to the Django root).
#   IMPORT_OUT    run log (default scripts/import_output.txt). The log is written on every run, also on failure.
#
# Footnotes (wagtail_footnotes): a page node may carry  "footnotes": [{"key": "fn1", "text": "<p>Reference text</p>"}]
# and the stream rich-text blocks cite them as  <footnote id="fn1"></footnote>. The import creates the Footnote rows,
# swaps each key for a fresh uuid and numbers the visible label by order of first appearance. On an update the
# footnotes are added to the page; existing ones are never deleted.

import json
import os
import re
import traceback
from uuid import uuid4

COMMIT = os.getenv("COMMIT", "0") == "1"
PUBLISH = os.getenv("PUBLISH", "0") == "1"

from django.apps import apps
from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.models import Max
from django.db.models import ForeignKey, ManyToManyField, OneToOneField
from django.utils.html import escape
from wagtail.fields import RichTextField, StreamField
from wagtail.models import Page

FILE_PATH = os.getenv("IMPORT_FILE", "scripts/import.json")
OUTPUT_PATH = os.getenv("IMPORT_OUT", "scripts/import_output.txt")
APP_LABEL = "main"

_output_lines = []
WARNINGS = []
FOOTNOTE_COUNTS = {}       # page id -> footnotes created for it

FOOTNOTE_REF_RE = re.compile(r'<footnote\s+id="([^"]+)"\s*(?:/>|>.*?</footnote>)', re.S)
MD_FOOTNOTE_RE = re.compile(r"\[\^[^\]\s]+\]")
HTML_TAG_RE = re.compile(r"</?[a-zA-Z][^>]*>")
BLOCK_START_RE = re.compile(r"<(p|h[1-6]|ul|ol|blockquote|hr|div|table)\b", re.I)


def log(msg):
    print(msg)
    _output_lines.append(msg)


def write_output():
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(_output_lines) + "\n")


class _DryRunRollback(Exception):
    pass


def describe(exc):
    if isinstance(exc, ValidationError):
        if hasattr(exc, "error_dict"):
            return json.dumps(exc.message_dict, default=str)
        return "; ".join(exc.messages)
    return f"{type(exc).__name__}: {exc}"


def to_richtext(value):
    """RichTextField auto-wrap, generic to any model: plain text or inline HTML -> <p>...</p>, block HTML passed through."""
    if not isinstance(value, str) or not value.strip():
        return value
    stripped = value.strip()
    if BLOCK_START_RE.match(stripped):
        return stripped
    return f"<p>{stripped}</p>" if HTML_TAG_RE.search(stripped) else f"<p>{escape(stripped)}</p>"


def route_fields(model_cls, fields):
    """Split a node's 'fields' dict into (plain_fields, relation_fields) via real field
    introspection — works for any model, no per-model/per-field-name list needed."""
    plain_fields, relation_fields = {}, {}
    for field_name, value in fields.items():
        field = model_cls._meta.get_field(field_name)
        if isinstance(field, (ForeignKey, OneToOneField, ManyToManyField)):
            relation_fields[field_name] = value
        elif isinstance(field, RichTextField):
            plain_fields[field_name] = to_richtext(value)
        else:
            plain_fields[field_name] = value
    return plain_fields, relation_fields


def sync_tree_fields(instance):
    """Pages are held in memory while children are added under them, so their path/depth/numchild go
    stale. Saving a stale copy (directly or through a revision) would overwrite the real tree values
    and corrupt the page tree. Always refresh them from the database right before saving."""
    row = Page.objects.filter(pk=instance.pk).values("path", "depth", "numchild").get()
    instance.path, instance.depth, instance.numchild = row["path"], row["depth"], row["numchild"]


def iter_strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for v in value:
            yield from iter_strings(v)
    elif isinstance(value, dict):
        for v in value.values():
            yield from iter_strings(v)


def rewrite_footnote_refs(value, fn_uuid, order):
    """Replace every <footnote id="key"> reference by <footnote id="uuid">label</footnote>; the label is the
    order of first appearance (the API recomputes the real numbering from the text)."""
    if isinstance(value, str):
        def sub(m):
            key = m.group(1)
            order.setdefault(key, len(order) + 1)
            return f'<footnote id="{fn_uuid[key]}">{order[key]}</footnote>'
        return FOOTNOTE_REF_RE.sub(sub, value)
    if isinstance(value, list):
        return [rewrite_footnote_refs(v, fn_uuid, order) for v in value]
    if isinstance(value, dict):
        return {k: rewrite_footnote_refs(v, fn_uuid, order) for k, v in value.items()}
    return value


def create_footnotes(instance, footnote_defs, fn_uuid):
    from wagtail_footnotes.models import Footnote
    last = Footnote.objects.filter(page_id=instance.pk).aggregate(m=Max("sort_order"))["m"] or 0
    for i, fd in enumerate(footnote_defs, start=1):
        Footnote.objects.create(
            page_id=instance.pk, uuid=fn_uuid[fd["key"]], text=to_richtext(fd["text"]),
            locale=instance.locale, sort_order=last + i,       # locale and sort_order have no default (D-032)
        )
    FOOTNOTE_COUNTS[instance.pk] = FOOTNOTE_COUNTS.get(instance.pk, 0) + len(footnote_defs)


def resolve_ref(value, client_key_map):
    if isinstance(value, int):
        return value
    if isinstance(value, str):
        if value not in client_key_map:
            raise ValueError(f"'{value}' is not a known client_key and is not an int page id.")
        return client_key_map[value]
    raise ValueError(f"Relation value {value!r} must be an int page id or a client_key string.")


# ---------------------------------------------------------------- validation

def validate(payload):
    errors = []
    seen_keys = set()
    key_model = {}          # client_key -> model class (None if the model name was invalid)
    update_ids = set()
    planned = {}            # pages this batch will create, for max_count checks

    pages = payload.get("pages", [])
    for i, node in enumerate(pages):
        where = f"pages[{i}]"
        model_cls = _validate_model(node, where, errors)

        action = node.get("action")
        if action not in ("create", "update"):
            errors.append(f"{where}: 'action' must be 'create' or 'update' (got {action!r}).")
        elif action == "create":
            has_parent_id = "parent_id" in node
            has_parent_ref = "parent_ref" in node
            if has_parent_id == has_parent_ref:
                errors.append(f"{where}: action='create' needs exactly one of 'parent_id' or 'parent_ref'.")
            if has_parent_ref and node["parent_ref"] not in seen_keys:
                errors.append(f"{where}: parent_ref '{node['parent_ref']}' does not refer to an earlier client_key.")
            if has_parent_id != has_parent_ref:
                _validate_placement(node, model_cls, key_model, planned, where, errors)
        elif action == "update":
            if "page_id" not in node:
                errors.append(f"{where}: action='update' needs 'page_id'.")
            else:
                _validate_update_target(node, model_cls, update_ids, where, errors)
            if "parent_id" in node or "parent_ref" in node:
                errors.append(f"{where}: action='update' cannot move a page; remove parent_id/parent_ref.")

        client_key = node.get("client_key")
        if client_key:
            if client_key in seen_keys:
                errors.append(f"{where}: duplicate client_key '{client_key}'.")
            seen_keys.add(client_key)
            key_model[client_key] = model_cls

        _validate_fields(node, model_cls, where, errors)
        _validate_footnotes(node, model_cls, where, errors)

    relationships = payload.get("relationships", [])
    for i, node in enumerate(relationships):
        where = f"relationships[{i}]"
        model_cls = _validate_model(node, where, errors)
        _validate_fields(node, model_cls, where, errors)

    _validate_relation_values(payload, key_model, errors)
    return errors


def _validate_model(node, where, errors):
    model_name = node.get("model")
    if not model_name:
        errors.append(f"{where}: missing 'model'.")
        return None
    try:
        return apps.get_model(APP_LABEL, model_name)
    except LookupError:
        errors.append(f"{where}: model '{model_name}' not found in app '{APP_LABEL}'.")
        return None


def _validate_fields(node, model_cls, where, errors):
    fields = node.get("fields", {})
    if not isinstance(fields, dict):
        errors.append(f"{where}: 'fields' must be an object.")
        return
    if model_cls is None:
        return
    for field_name, value in fields.items():
        try:
            field = model_cls._meta.get_field(field_name)
        except Exception:
            errors.append(f"{where}: model '{model_cls.__name__}' has no field '{field_name}'.")
            continue
        if isinstance(field, StreamField):
            _validate_stream(field, value, f"{where}.fields.{field_name}", errors)


def _validate_footnotes(node, model_cls, where, errors):
    fields = node.get("fields") if isinstance(node.get("fields"), dict) else {}
    stream_refs, plain_refs = set(), {}
    for name, value in fields.items():
        is_stream = False
        if model_cls is not None:
            try:
                is_stream = isinstance(model_cls._meta.get_field(name), StreamField)
            except Exception:
                pass
        for text in iter_strings(value):
            for m in FOOTNOTE_REF_RE.finditer(text):
                if is_stream:
                    stream_refs.add(m.group(1))
                else:
                    plain_refs.setdefault(name, set()).add(m.group(1))
            if MD_FOOTNOTE_RE.search(text):
                WARNINGS.append(f"{where}.fields.{name}: contains a markdown-style footnote marker such as [^1]. "
                                f"It will be shown as plain text; use <footnote id=\"key\"></footnote> inside a stream rich-text block.")
    for name in plain_refs:
        errors.append(f"{where}.fields.{name}: footnote references only work inside stream rich-text blocks, "
                      f"not in this plain field. Move the reference into a stream block (for example the body).")

    defs = node.get("footnotes")
    if defs is None:
        defs = []
    if not isinstance(defs, list):
        errors.append(f"{where}.footnotes: must be a list of {{\"key\": ..., \"text\": ...}}.")
        return
    keys = []
    for j, fd in enumerate(defs):
        if not isinstance(fd, dict) or not isinstance(fd.get("key"), str) or not fd["key"].strip() \
                or not isinstance(fd.get("text"), str) or not fd["text"].strip():
            errors.append(f"{where}.footnotes[{j}]: needs a non-empty 'key' and 'text' (both strings).")
        elif fd["key"] in keys:
            errors.append(f"{where}.footnotes[{j}]: duplicate key '{fd['key']}'.")
        else:
            keys.append(fd["key"])
    if defs:
        try:
            import wagtail_footnotes  # noqa: F401
        except ImportError:
            errors.append(f"{where}.footnotes: the wagtail_footnotes package is not installed.")
    for key in sorted(stream_refs - set(keys)):
        errors.append(f"{where}: the text cites footnote '{key}', which is not defined in this page's 'footnotes'.")
    for key in keys:
        if key not in stream_refs:
            errors.append(f"{where}.footnotes: '{key}' is never cited in a stream block, so the API would drop it.")


def _validate_stream(field, raw, where, errors):
    """Generic StreamField check driven by the field's own block definitions. Wagtail silently drops
    blocks whose type it does not know, so unknown types are reported here instead."""
    block = field.stream_block
    if not isinstance(raw, list):
        errors.append(f"{where}: must be a list of {{\"type\": ..., \"value\": ...}} blocks.")
        return
    ok = True
    for j, item in enumerate(raw):
        if not isinstance(item, dict) or "type" not in item or "value" not in item:
            errors.append(f"{where}[{j}]: each block needs 'type' and 'value'.")
            ok = False
        elif item["type"] not in block.child_blocks:
            allowed = ", ".join(sorted(block.child_blocks))
            errors.append(f"{where}[{j}]: unknown block type {item['type']!r} (allowed: {allowed}).")
            ok = False
    if not ok:
        return
    try:
        block.clean(block.to_python(raw))
    except ValidationError as exc:      # StreamBlockValidationError is a ValidationError
        data = exc.as_json_data() if hasattr(exc, "as_json_data") else str(exc)
        errors.append(f"{where}: {json.dumps(data, default=str)}")
    except Exception as exc:
        errors.append(f"{where}: block validation raised {type(exc).__name__}: {exc}")


def _validate_placement(node, model_cls, key_model, planned, where, errors):
    """The page type must be allowed under its parent (both sides of parent_page_types / subpage_types)."""
    if model_cls is None:
        return
    parent = None
    if "parent_id" in node:
        pid = node["parent_id"]
        if isinstance(pid, bool) or not isinstance(pid, int):
            errors.append(f"{where}: parent_id must be an integer page id.")
            return
        parent = Page.objects.filter(pk=pid).first()
        if parent is None:
            errors.append(f"{where}: parent_id {pid} does not exist.")
            return
        parent_cls = parent.specific_class
        if parent_cls is None:
            errors.append(f"{where}: parent page {pid} has a page type that no longer exists in the code.")
            return
    else:
        parent_cls = key_model.get(node["parent_ref"])
        if parent_cls is None:
            return
    child_ok = parent_cls in model_cls.allowed_parent_page_models()
    parent_ok = model_cls in parent_cls.allowed_subpage_models()
    if not (child_ok and parent_ok):
        errors.append(
            f"{where}: {model_cls.__name__} may not be created under {parent_cls.__name__} "
            f"(parent_page_types of {model_cls.__name__} allow it: {child_ok}; "
            f"subpage_types of {parent_cls.__name__} allow it: {parent_ok})."
        )
    else:
        _check_counts(model_cls, parent, parent.pk if parent is not None else node["parent_ref"], planned, where, errors)


def _check_counts(model_cls, parent, parent_key, planned, where, errors):
    """max_count / max_count_per_parent, counting the pages this same batch already plans to create."""
    n_model = planned.get(model_cls, 0)
    n_parent = planned.get((model_cls, parent_key), 0)
    if model_cls.max_count is not None and model_cls.objects.count() + n_model >= model_cls.max_count:
        errors.append(f"{where}: {model_cls.__name__} allows at most {model_cls.max_count} page(s) on the whole site (max_count).")
    if model_cls.max_count_per_parent is not None:
        existing = model_cls.objects.child_of(parent).count() if parent is not None else 0
        if existing + n_parent >= model_cls.max_count_per_parent:
            errors.append(f"{where}: {model_cls.__name__} allows at most {model_cls.max_count_per_parent} page(s) "
                          f"per parent (max_count_per_parent).")
    planned[model_cls] = n_model + 1
    planned[(model_cls, parent_key)] = n_parent + 1


def _validate_update_target(node, model_cls, update_ids, where, errors):
    page_id = node["page_id"]
    if isinstance(page_id, bool) or not isinstance(page_id, int):
        errors.append(f"{where}: page_id must be an integer page id.")
        return
    if page_id in update_ids:
        errors.append(f"{where}: page_id {page_id} is updated more than once; merge the updates into one node.")
    update_ids.add(page_id)
    if model_cls is not None and not model_cls.objects.filter(pk=page_id).exists():
        errors.append(f"{where}: no {model_cls.__name__} with page_id {page_id}.")


def _validate_relation_values(payload, key_model, errors):
    """Shape and existence of every FK / M2M value: ids must exist (and meet limit_choices_to when it is
    a plain dict), client_keys must be defined in pages[] and be of the right page type."""
    for section in ("pages", "relationships"):
        for i, node in enumerate(payload.get(section, [])):
            where = f"{section}[{i}]"
            fields = node.get("fields")
            try:
                model_cls = apps.get_model(APP_LABEL, node.get("model"))
            except Exception:
                continue
            if not isinstance(fields, dict):
                continue
            for field_name, value in fields.items():
                try:
                    field = model_cls._meta.get_field(field_name)
                except Exception:
                    continue
                if not isinstance(field, (ForeignKey, OneToOneField, ManyToManyField)):
                    continue
                at = f"{where}.fields.{field_name}"
                target = field.related_model
                is_m2m = isinstance(field, ManyToManyField)
                if is_m2m and not isinstance(value, list):
                    errors.append(f"{at}: many-to-many needs a list of ids / client_keys.")
                    continue
                limit = field.remote_field.limit_choices_to
                for item in (value if is_m2m else [value]):
                    if isinstance(item, bool) or not isinstance(item, (int, str)):
                        errors.append(f"{at}: {item!r} must be an integer id or a client_key string.")
                    elif isinstance(item, str):
                        if item not in key_model:
                            errors.append(f"{at}: '{item}' is not a client_key defined in pages[].")
                        elif key_model[item] is not None and not issubclass(key_model[item], target):
                            errors.append(f"{at}: client_key '{item}' is a {key_model[item].__name__}, "
                                          f"but this field needs a {target.__name__}.")
                    else:
                        qs = target.objects.filter(pk=item)
                        if isinstance(limit, dict):
                            qs = qs.filter(**limit)
                        if not qs.exists():
                            extra = f" meeting {limit}" if isinstance(limit, dict) else ""
                            errors.append(f"{at}: no {target.__name__} with id {item}{extra}.")


# ---------------------------------------------------------------- execution

def process_pages(pages, client_key_map, log_rows, deferred_relations, instances, created_ids):
    for i, node in enumerate(pages):
        try:
            _process_page(node, client_key_map, log_rows, deferred_relations, instances, created_ids)
        except Exception as exc:
            label = node.get("client_key") or node.get("model")
            raise RuntimeError(f"pages[{i}] ({label}, {node.get('action')}): {describe(exc)}") from exc


def _process_page(node, client_key_map, log_rows, deferred_relations, instances, created_ids):
    model_cls = apps.get_model(APP_LABEL, node["model"])
    footnote_defs = node.get("footnotes") or []
    fn_uuid = {fd["key"]: uuid4() for fd in footnote_defs}
    fields_in = node.get("fields", {})
    if footnote_defs:
        fields_in = rewrite_footnote_refs(fields_in, fn_uuid, {})
    plain_fields, relation_fields = route_fields(model_cls, fields_in)

    if node["action"] == "create":
        parent_id = node["parent_id"] if "parent_id" in node else client_key_map[node["parent_ref"]]
        parent = Page.objects.get(pk=parent_id)
        plain_fields.setdefault("live", False)      # publishing happens after relations are linked
        instance = model_cls(**plain_fields)
        parent.add_child(instance=instance)
        page_id = instance.pk
        created_ids.add(page_id)
    else:
        page_id = node["page_id"]
        page = model_cls.objects.get(pk=page_id)
        instance = page.get_latest_revision_as_object()     # newest draft, so an editor's unpublished edits are kept
        for k, v in plain_fields.items():           # not saved to the row: goes into a revision (finalize_pages)
            setattr(instance, k, v)

    if footnote_defs:
        create_footnotes(instance, footnote_defs, fn_uuid)      # before the revision is saved, so it carries them
    instances[page_id] = instance
    if node.get("client_key"):
        client_key_map[node["client_key"]] = page_id

    log_rows.append((node.get("client_key"), node["model"], node["action"], page_id))
    for field_name, raw_value in relation_fields.items():
        deferred_relations.append((page_id, model_cls, field_name, raw_value))


def resolve_page_relations(deferred_relations, client_key_map, instances, created_ids):
    touched = {}
    for page_id, model_cls, field_name, raw_value in deferred_relations:
        instance = instances[page_id]
        touched[page_id] = instance
        field = model_cls._meta.get_field(field_name)
        if isinstance(field, ManyToManyField):
            getattr(instance, field_name).set([resolve_ref(v, client_key_map) for v in raw_value])
        else:
            setattr(instance, f"{field_name}_id", resolve_ref(raw_value, client_key_map))
    for page_id, instance in touched.items():
        if page_id in created_ids:
            sync_tree_fields(instance)
            instance.save()     # Page.save() runs full_clean(); updated pages are saved via their revision


def finalize_pages(instances, outcomes):
    """Every created/updated page gets a revision, so the admin editor starts from what was imported.
    With PUBLISH the revision is published (signals fire, numbering is allocated). In a dry run the
    publish-time rules are checked without publishing, so no signals or webhooks fire."""
    for page_id, instance in instances.items():
        try:
            sync_tree_fields(instance)
            revision = instance.save_revision()
            if not PUBLISH:
                outcomes[page_id] = "draft revision"
            elif COMMIT:
                revision.publish()
                outcomes[page_id] = "published"
            else:
                instance.live = True
                instance.full_clean()
                outcomes[page_id] = "publish checked (dry run)"
        except Exception as exc:
            raise RuntimeError(f"{type(instance).__name__} id {page_id} ({instance.title!r}), "
                               f"{'publishing' if PUBLISH else 'saving revision'}: {describe(exc)}") from exc


def process_relationships(relationships, client_key_map, log_rows):
    for i, node in enumerate(relationships):
        model_cls = apps.get_model(APP_LABEL, node["model"])
        plain_fields, relation_fields = route_fields(model_cls, node.get("fields", {}))

        kwargs = dict(plain_fields)
        for field_name, raw_value in relation_fields.items():
            kwargs[f"{field_name}_id"] = resolve_ref(raw_value, client_key_map)

        instance, created = model_cls.objects.get_or_create(**kwargs)
        try:
            instance.clean()
        except ValidationError as e:
            raise RuntimeError(f"relationships[{i}] validation failed for {model_cls.__name__} id {instance.pk}: {describe(e)}")

        log_rows.append((node["model"], kwargs, "created" if created else "already existed"))


def report(prefix, page_rows, rel_rows, outcomes):
    for client_key, model_name, action, page_id in page_rows:
        what = f"{action} -> {outcomes.get(page_id, '')}"
        if FOOTNOTE_COUNTS.get(page_id):
            what += f" +{FOOTNOTE_COUNTS[page_id]} footnote(s)"
        log(f"  {what:48s} {model_name:20s} id={page_id}  key={client_key or '(none)'}")
    for model_name, kwargs, status in rel_rows:
        log(f"  relation {model_name:20s} {kwargs}  [{status}]")


def run():
    log(f"Mode: {'COMMIT' if COMMIT else 'DRY RUN'} | PUBLISH: {'on' if PUBLISH else 'off'} | file: {FILE_PATH}")
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        payload = json.load(f)

    errors = validate(payload)
    if errors:
        log(f"VALIDATION FAILED — {len(errors)} problem(s), nothing written:")
        for e in errors:
            log(f"  - {e}")
        for w in WARNINGS:
            log(f"  WARNING: {w}")
        write_output()
        return

    log("Validation passed.")
    for w in WARNINGS:
        log(f"  WARNING: {w}")

    client_key_map = {}
    page_rows = []
    rel_rows = []
    deferred_relations = []
    instances = {}
    created_ids = set()
    outcomes = {}

    try:
        with transaction.atomic():
            process_pages(payload.get("pages", []), client_key_map, page_rows, deferred_relations, instances, created_ids)
            resolve_page_relations(deferred_relations, client_key_map, instances, created_ids)
            process_relationships(payload.get("relationships", []), client_key_map, rel_rows)
            finalize_pages(instances, outcomes)

            if not COMMIT:
                raise _DryRunRollback()

    except _DryRunRollback:
        log("DRY RUN — nothing committed. Would have done:")
        report("would", page_rows, rel_rows, outcomes)
        log(f"{len(page_rows)} page(s), {len(deferred_relations)} relation field(s), {len(rel_rows)} relationship(s). Set COMMIT=1 to apply.")
        write_output()
        return

    log(f"Committed {len(page_rows)} page(s), {len(rel_rows)} relationship(s):")
    report("done", page_rows, rel_rows, outcomes)
    write_output()


def main():
    try:
        run()
    except Exception as exc:
        log(f"FAILED — the import transaction was rolled back, nothing committed. {describe(exc)}")
        log(traceback.format_exc())
        write_output()


main()
