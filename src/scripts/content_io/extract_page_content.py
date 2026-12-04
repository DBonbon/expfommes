# Extract the Content-tab fields of a page and all its descendants (live AND draft).
# Run through the Django shell (see D-021 / D-031):
#   [ROOT_IDS=3] [CONTENT_OUT=path] python manage.py shell < scripts/content_io/extract_page_content.py
#
# Output: JSON file, one entry per page, ordered by tree path.
# - Draft state: if a page has unpublished changes, the LATEST REVISION is exported
#   (what the editor sees), otherwise the live content.
# - Only fields in content_panels (+ extra_panels tabs) are exported.
#   promote_panels (SEO) and settings_panels are skipped.

import json
from django.core.exceptions import FieldDoesNotExist
from modelcluster.models import get_serializable_data_for_fields
from wagtail.models import Page

import os
ROOT_IDS = [int(x) for x in os.getenv("ROOT_IDS", "3").split(",")]
OUTPUT = os.getenv("CONTENT_OUT", "/tmp/page_content.json")


def panel_field_names(panels):
    for p in panels:
        if hasattr(p, "relation_name"):          # InlinePanel (e.g. footnotes)
            yield p.relation_name
        elif hasattr(p, "field_name"):           # FieldPanel / TitleFieldPanel / AutocompletePanel
            yield p.field_name
        elif hasattr(p, "children"):             # MultiFieldPanel / FieldRowPanel / ObjectList
            yield from panel_field_names(p.children)


def content_field_names(cls):
    names = list(panel_field_names(getattr(cls, "content_panels", [])))
    for attr, _heading in getattr(cls, "extra_panels", []) or []:
        names += list(panel_field_names(getattr(cls, attr, [])))
    seen, out = set(), []
    for n in names:
        if n not in seen:
            seen.add(n)
            out.append(n)
    return out


def serialize(obj, name):
    try:
        f = obj._meta.get_field(name)
    except FieldDoesNotExist:
        f = None
    # reverse relation / inline children (InlinePanel)
    if f is None or (f.auto_created and not f.concrete):
        rel = getattr(obj, name, None)
        if hasattr(rel, "all"):
            return [get_serializable_data_for_fields(c) for c in rel.all()]
        return rel
    if f.many_to_many:
        return [x.pk for x in getattr(obj, name).all()]
    if f.is_relation:
        return getattr(obj, f.attname)
    v = getattr(obj, name)
    if hasattr(v, "get_prep_value"):             # StreamValue
        return v.get_prep_value()
    return v


pages_by_id = {}
for root_id in ROOT_IDS:
    root = Page.objects.get(id=root_id)
    for p in Page.objects.descendant_of(root, inclusive=True):
        pages_by_id[p.id] = p
pages = sorted(pages_by_id.values(), key=lambda p: p.path)

result = []
for page in pages:
    specific = page.specific
    obj = specific.get_latest_revision_as_object() if specific.has_unpublished_changes else specific
    row = {
        "id": page.id,
        "depth": page.depth,
        "slug": page.slug,
        "locale": page.locale.language_code,
        "type": specific.__class__.__name__,
        "live": page.live,
        "has_unpublished_changes": page.has_unpublished_changes,
        "content": {n: serialize(obj, n) for n in content_field_names(specific.__class__)},
    }
    result.append(row)

with open(OUTPUT, "w", encoding="utf-8") as fh:
    json.dump(result, fh, ensure_ascii=False, indent=2, default=str)

print(f"Exported {len(result)} pages -> {OUTPUT}")
