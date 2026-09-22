# src/documentation/page_catalog/inventory.py
"""Backend inventory: extraction, normalization, fingerprint, snapshot diff."""
import hashlib
import json

from django.conf import settings
from django.db import models
from django.utils import translation
from wagtail.fields import StreamField
from wagtail.models import Page, get_page_models

SCHEMA_VERSION = 1

# Keys of the structural section, in report order. Only these feed the
# fingerprint, so only these can open a catalog review.
STRUCTURAL_KEYS = (
    "is_creatable",
    "max_count",
    "max_count_per_parent",
    "parent_page_types",
    "subpage_types",
    "streamfields",
    "page_relations",
)


def _label(model):
    return model._meta.label  # e.g. "main.SectionLandingPage"


def _is_page_model(model):
    return isinstance(model, type) and issubclass(model, Page)


def discover_page_models(app_label="main"):
    """Every concrete Wagtail Page model of the app, sorted by label."""
    return sorted(
        (m for m in get_page_models() if m._meta.app_label == app_label),
        key=_label,
    )


def _page_core_field_names():
    # Everything wagtailcore.Page declares, incl. generic relations Django copies
    # onto each subclass (_revisions, workflow states, search index entries).
    return {f.name for f in Page._meta.get_fields()}


def _own_forward_fields(model):
    """Forward fields of the page, excluding wagtailcore.Page's own fields and auto links."""
    core = _page_core_field_names()
    for field in model._meta.get_fields():
        if not isinstance(field, models.Field):
            continue  # reverse relations are handled separately
        if field.auto_created or field.model is Page or field.name in core:
            continue
        yield field


def _relation_string(field, target, via=None):
    prefix = f"{via}:" if via else ""
    return f"{prefix}{field.name}->{_label(target)}"


def _via_page_relations(model):
    """
    Page-to-page links held in an intermediate model that points at this page
    (ParentalKey inlines, plain relationship models such as
    DecisionPolicyRelationship). Recorded as "<Model>.<fk_to_us>:<field>-><target>".
    """
    found = []
    for rel in model._meta.related_objects:
        holder = rel.related_model
        if rel.field.related_model is not model:
            continue  # points at a parent class, not at this page type
        if holder._meta.auto_created or _is_page_model(holder):
            continue  # m2m through tables / other pages' own forward links
        via = f"{_label(holder)}.{rel.field.name}"
        for other in holder._meta.get_fields():
            if not isinstance(other, models.Field) or other is rel.field:
                continue
            if other.is_relation and _is_page_model(other.related_model):
                found.append(_relation_string(other, other.related_model, via=via))
    return found


def extract_page_record(model):
    streamfield_blocks = {}
    page_relations = []
    supporting_relations = []

    for field in _own_forward_fields(model):
        if isinstance(field, StreamField):
            streamfield_blocks[field.name] = sorted(field.stream_block.child_blocks.keys())
            continue
        if field.is_relation and field.related_model is not None:
            target = field.related_model
            if _is_page_model(target):
                page_relations.append(_relation_string(field, target))
            else:
                supporting_relations.append(_relation_string(field, target))

    page_relations.extend(_via_page_relations(model))

    structure = {
        "is_creatable": bool(model.is_creatable),
        "max_count": model.max_count,
        "max_count_per_parent": model.max_count_per_parent,
        "parent_page_types": sorted(_label(m) for m in model.allowed_parent_page_models()),
        "subpage_types": sorted(_label(m) for m in model.allowed_subpage_models()),
        "streamfields": sorted(streamfield_blocks),
        "page_relations": sorted(set(page_relations)),
    }
    return {
        "model": _label(model),
        "class_name": model.__name__,
        "display_name": str(model._meta.verbose_name),
        "module": model.__module__,
        "structure": structure,
        "capabilities": {
            "streamfield_blocks": streamfield_blocks,
            "supporting_relations": sorted(set(supporting_relations)),
        },
        "fingerprint": fingerprint(structure),
    }


def fingerprint(structure):
    canonical = json.dumps(structure, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:12]


def build_inventory(app_label="main"):
    """{label: record} for the current backend. No database access."""
    with translation.override(settings.LANGUAGE_CODE):
        return {_label(m): extract_page_record(m) for m in discover_page_models(app_label)}


# --------------------------------------------------------------------------- #
# Snapshot (backend-state.json)
# --------------------------------------------------------------------------- #

def build_snapshot(pages, app_label, previous=None, keep_fingerprints=None):
    """
    Deterministic snapshot (no timestamps, so an unchanged backend gives an
    unchanged file). `structure_archive` keeps the structure behind every
    fingerprint still referenced (current, or a catalog reviewed_fingerprint),
    so an open review can always show exactly what changed since review.
    """
    keep_fingerprints = keep_fingerprints or {}
    old_archive = (previous or {}).get("structure_archive", {})
    archive = {}
    for label, record in pages.items():
        entries = {record["fingerprint"]: record["structure"]}
        reviewed = keep_fingerprints.get(label)
        if reviewed and reviewed in old_archive.get(label, {}):
            entries[reviewed] = old_archive[label][reviewed]
        archive[label] = entries
    return {
        "schema_version": SCHEMA_VERSION,
        "app_label": app_label,
        "pages": pages,
        "structure_archive": archive,
    }


def dump_snapshot(snapshot):
    return json.dumps(snapshot, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def _list_changes(key, old, new):
    old, new = set(old or []), set(new or [])
    changes = [f"{key}: + {item}" for item in sorted(new - old)]
    changes += [f"{key}: - {item}" for item in sorted(old - new)]
    return changes


def diff_structure(old, new):
    changes = []
    for key in STRUCTURAL_KEYS:
        a, b = (old or {}).get(key), (new or {}).get(key)
        if isinstance(a, list) or isinstance(b, list):
            changes += _list_changes(key, a, b)
        elif a != b:
            changes.append(f"{key}: {a!r} → {b!r}")
    return changes


def diff_records(old, new):
    """(structural_changes, other_changes) between two records of one page type."""
    structural = diff_structure(old["structure"], new["structure"])
    other = []
    old_blocks = old["capabilities"]["streamfield_blocks"]
    new_blocks = new["capabilities"]["streamfield_blocks"]
    for name in sorted(set(old_blocks) & set(new_blocks)):
        other += _list_changes(f"blocks[{name}]", old_blocks[name], new_blocks[name])
    other += _list_changes(
        "supporting_relations",
        old["capabilities"]["supporting_relations"],
        new["capabilities"]["supporting_relations"],
    )
    for key in ("display_name", "class_name", "module"):
        if old.get(key) != new.get(key):
            other.append(f"{key}: {old.get(key)!r} → {new.get(key)!r}")
    return structural, other


NEW = "NEW"
REMOVED = "REMOVED"
UNCHANGED = "UNCHANGED"
CHANGED_REVIEW = "CHANGED — CATALOG REVIEW RECOMMENDED"
CHANGED_NO_REVIEW = "CHANGED — NO CATALOG REVIEW INDICATED"


def compare_snapshots(previous_pages, current_pages):
    """{label: {"status": ..., "structural": [...], "other": [...]}}. Descriptive only."""
    result = {}
    for label in sorted(set(previous_pages) | set(current_pages)):
        if label not in previous_pages:
            result[label] = {"status": NEW, "structural": [], "other": []}
        elif label not in current_pages:
            result[label] = {"status": REMOVED, "structural": [], "other": []}
        else:
            structural, other = diff_records(previous_pages[label], current_pages[label])
            status = CHANGED_REVIEW if structural else CHANGED_NO_REVIEW if other else UNCHANGED
            result[label] = {"status": status, "structural": structural, "other": other}
    return result