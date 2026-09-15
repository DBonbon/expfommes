# src/scripts/topic_import/import_topics.py
# scripts/tmp/import_topics.py
#
# Run via `manage.py shell <`, matching D-021/D-031/D-043 in decisions.md —
# this is deliberately NOT a Django management command. Production content
# changes go through `ssh render` -> `python manage.py shell` -> paste/pipe
# a script, specifically to avoid a deploy cycle. A BaseCommand under
# main/management/commands/ would need to ship with a git deploy before
# `manage.py import_topics` could find it, which defeats that point.
#
# Usage (matches the extract_page_tree.py pattern in D-031):
#   cd src && python manage.py shell < ../scripts/tmp/import_topics.py
#
# Config is via env vars (stdin is taken by the script itself, so no argv):
#   IMPORT_JSON_PATH  - path to the JSON file (default: ./fommes_topics_import_v1.json,
#                        i.e. same folder as this script when run from scripts/tmp/)
#   IMPORT_PUBLISH    - "0" to save as drafts instead of publishing (default: "1")
#   IMPORT_DRY_RUN    - "1" to roll back all DB changes at the end (default: "0")
#
# Example:
#   IMPORT_DRY_RUN=1 python manage.py shell < ../scripts/tmp/import_topics.py

import json
import os

from django.db import models, transaction
from django.utils.html import escape
from wagtail.models import Page

from main.pages.topic import TopicPage
from main.snippets.topic_graph import RELATION_TYPES, SYMMETRIC_RELATIONS, TopicRelationship

VALID_RELATION_TYPES = {key for key, _ in RELATION_TYPES}
PAGE_TYPE_MODELS = {"TopicPage": TopicPage}

JSON_PATH = os.environ.get("IMPORT_JSON_PATH", "./fommes_topics_import_v1.json")
PUBLISH = os.environ.get("IMPORT_PUBLISH", "1") != "0"
DRY_RUN = os.environ.get("IMPORT_DRY_RUN", "0") == "1"

report = {"created": [], "updated": [], "relationships_created": [], "skipped": [], "errors": []}
ref_map = {}  # ref -> TopicPage, scoped to this run


# ---------------------------------------------------------------- pages

def import_pages(pages):
    for entry in pages:
        ref = entry.get("ref")
        if not ref:
            report["errors"].append({"entry": entry, "reason": "Every pages[] entry requires a 'ref'."})
            continue
        if ref in ref_map:
            report["errors"].append({"entry": entry, "reason": f"Duplicate ref '{ref}' in this file."})
            continue

        op = entry.get("operation")
        if op == "update":
            update_page(entry, ref)
        elif op == "create":
            create_page(entry, ref)
        else:
            report["errors"].append({"entry": entry, "reason": f"Unknown operation '{op}'. Expected 'update' or 'create'."})


def update_page(entry, ref):
    page_id = entry.get("id")
    if page_id is None:
        report["errors"].append({"entry": entry, "reason": f"ref '{ref}': update requires 'id'."})
        return

    try:
        page = TopicPage.objects.get(pk=page_id)
    except TopicPage.DoesNotExist:
        report["errors"].append({"entry": entry, "reason": f"ref '{ref}': TopicPage id={page_id} does not exist. No page was created."})
        return

    if entry.get("move", False):
        report["errors"].append({
            "entry": entry,
            "reason": f"ref '{ref}' (id={page_id}): 'move': true is not supported. No fields were changed for this page.",
        })
        return

    changed_fields = []
    if "title" in entry:
        page.title = entry["title"]
        changed_fields.append("title")
    if "topic_type" in entry:
        page.topic_type = entry["topic_type"]
        changed_fields.append("topic_type")
    if "summary" in entry:
        page.summary = to_richtext(entry["summary"])
        changed_fields.append("summary")
    if "body" in entry:
        page.body = entry["body"]
        changed_fields.append("body")

    if changed_fields:
        try:
            with transaction.atomic():
                page.save()
                if PUBLISH:
                    page.save_revision().publish()
        except Exception as e:
            report["errors"].append({"entry": entry, "reason": f"Save failed: {e}"})
            return
        report["updated"].append({"ref": ref, "id": page_id, "title": page.title, "fields": changed_fields})
    else:
        report["skipped"].append({"ref": ref, "id": page_id, "reason": "No updatable fields supplied."})

    ref_map[ref] = page  # register even when unchanged, so relationships can point at it


def create_page(entry, ref):
    parent_id = entry.get("parent_id")
    page_type = entry.get("page_type", "TopicPage")
    title = entry.get("title")
    slug = entry.get("slug")

    if not parent_id or not title or not slug:
        report["errors"].append({"entry": entry, "reason": f"ref '{ref}': create requires 'parent_id', 'title', and 'slug'."})
        return

    model = PAGE_TYPE_MODELS.get(page_type)
    if model is None:
        report["errors"].append({"entry": entry, "reason": f"ref '{ref}': unsupported page_type '{page_type}'. Only 'TopicPage' is supported."})
        return

    try:
        parent = Page.objects.get(pk=parent_id).specific
    except Page.DoesNotExist:
        report["errors"].append({"entry": entry, "reason": f"ref '{ref}': parent_id={parent_id} does not exist."})
        return

    existing = TopicPage.objects.child_of(parent).filter(slug=slug).first()
    if existing:
        ref_map[ref] = existing
        report["skipped"].append({
            "ref": ref, "title": title, "slug": slug, "parent_id": parent_id,
            "reason": f"Slug '{slug}' already exists under parent {parent_id} (existing id={existing.id}).",
        })
        return

    new_page = model(
        title=title,
        slug=slug,
        topic_type=entry.get("topic_type", "concept"),
        summary=to_richtext(entry.get("summary", "")),
        body=entry.get("body", []),
    )

    try:
        with transaction.atomic():
            parent.add_child(instance=new_page)
            if PUBLISH:
                new_page.save_revision().publish()
    except Exception as e:
        report["errors"].append({"entry": entry, "reason": f"ref '{ref}': create failed: {e}"})
        return

    ref_map[ref] = new_page
    report["created"].append({"ref": ref, "id": new_page.id, "title": new_page.title, "slug": new_page.slug, "parent_id": parent_id})


# --------------------------------------------------------- relationships

def import_relationships(relationships):
    for rel in relationships:
        from_ref = rel.get("from_ref")
        to_ref = rel.get("to_ref")
        relation_type = rel.get("relation_type")

        if not from_ref or not to_ref or not relation_type:
            report["errors"].append({"entry": rel, "reason": "relationship requires 'from_ref', 'to_ref', and 'relation_type'."})
            continue

        if relation_type not in VALID_RELATION_TYPES:
            report["errors"].append({
                "entry": rel,
                "reason": f"relation_type '{relation_type}' is not a valid TopicRelationship choice. Valid choices: {sorted(VALID_RELATION_TYPES)}",
            })
            continue

        from_page = resolve_ref(from_ref, rel)
        to_page = resolve_ref(to_ref, rel)
        if from_page is None or to_page is None:
            continue

        if from_page.pk == to_page.pk:
            report["errors"].append({"entry": rel, "reason": f"'{from_ref}' cannot relate to itself."})
            continue

        if relation_type in SYMMETRIC_RELATIONS:
            already = TopicRelationship.objects.filter(relation_type=relation_type).filter(
                models.Q(from_topic=from_page, to_topic=to_page) | models.Q(from_topic=to_page, to_topic=from_page)
            ).first()
            if already:
                report["skipped"].append({
                    "from_ref": from_ref, "to_ref": to_ref, "relation_type": relation_type,
                    "reason": "Symmetric relationship already exists in either direction.",
                })
                continue

        try:
            with transaction.atomic():
                obj, created = TopicRelationship.objects.get_or_create(
                    from_topic=from_page, to_topic=to_page, relation_type=relation_type,
                )
        except Exception as e:
            report["errors"].append({"entry": rel, "reason": f"Could not create relationship: {e}"})
            continue

        if created:
            report["relationships_created"].append({"from_ref": from_ref, "to_ref": to_ref, "relation_type": relation_type})
        else:
            report["skipped"].append({
                "from_ref": from_ref, "to_ref": to_ref, "relation_type": relation_type,
                "reason": "Relationship already existed.",
            })


def resolve_ref(ref, rel):
    page = ref_map.get(ref)
    if page is None:
        report["errors"].append({
            "entry": rel,
            "reason": f"ref '{ref}' was not found among this file's pages[] (missing, misspelled, or its page entry failed).",
        })
        return None
    return page


# -------------------------------------------------------------- helpers

def to_richtext(text):
    if not text:
        return ""
    stripped = text.strip()
    if stripped.startswith("<"):
        return stripped
    return f"<p>{escape(stripped)}</p>"


def plain_text_to_streamfield(body_text):
    if not body_text:
        return []
    paragraphs = [p.strip() for p in body_text.split("\n\n") if p.strip()]
    html_parts = [p if p.startswith("<") else f"<p>{escape(p)}</p>" for p in paragraphs]
    return [("rich_text", "".join(html_parts))]


# ------------------------------------------------------------------ run

with open(JSON_PATH, "r", encoding="utf-8") as f:
    _data = json.load(f)

with transaction.atomic():
    import_pages(_data.get("pages", []))
    import_relationships(_data.get("relationships", []))
    if DRY_RUN:
        transaction.set_rollback(True)

print(f"\n--- import_topics report (dry_run={DRY_RUN}, publish={PUBLISH}) ---")
print(json.dumps(report, indent=2, default=str))