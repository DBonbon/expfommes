# src/documentation/page_guides/state.py
"""Page Guide state file: build, serialize, and a read-only joined preview."""
import json

from .extract import SCHEMA_VERSION, extract_page_guide

CATALOG_OWNED = {  # Page Catalog facts shown in the preview, never stored in Page Guide state
    "structure": ("parent_page_types", "subpage_types", "is_creatable", "max_count",
                  "max_count_per_parent", "streamfields", "page_relations"),
    "capabilities": ("supporting_relations",),
}


def build_state(models, catalog_state, previous=None):
    """Update `previous` with fresh entries for `models`; other entries are kept."""
    pages = dict((previous or {}).get("pages") or {})
    for model in models:
        pages[model._meta.label] = extract_page_guide(model, catalog_state)
    return {
        "schema_version": SCHEMA_VERSION,
        "page_catalog_state": "documentation/page_catalog/backend-state.json",
        "pages": {k: pages[k] for k in sorted(pages)},
    }


def dump_state(state):
    # No sort_keys: panel, field and block order is meaningful and deterministic.
    return json.dumps(state, indent=2, ensure_ascii=False) + "\n"


def preview(entry, catalog_state, catalog_entries):
    """Non-authoritative joined view, showing what later assembly would combine."""
    label = entry["model"]
    cat = catalog_state["pages"][label]
    human = catalog_entries.get(label, {})
    return {
        "model": label,
        "page_catalog (referenced, not stored in page guide state)": {
            "fingerprint_matches": cat["fingerprint"] == entry["page_catalog"]["fingerprint"],
            "name": human.get("name"),
            "purpose": human.get("purpose"),
            **{k: cat[section][k] for section, keys in CATALOG_OWNED.items() for k in keys},
        },
        "page_guide (machine-derived)": entry,
    }


# --------------------------------------------------------------------------- population
def resolve_population(catalog, catalog_state):
    """
    Page Guide population = Page Catalog entries with admin_relevance true.
    Returns (labels, problems). A relevant entry that cannot get a guide is a
    reported problem with a reason, never a silent omission.
    """
    labels, problems = [], []
    backend = set((catalog_state.get("pages") or {}))
    for label in sorted(catalog.entries):
        if not catalog.relevant(label):
            continue
        if label in catalog.problems:
            problems.append((label, "catalog entry incomplete/invalid: " + "; ".join(catalog.problems[label])))
        elif label not in backend:
            problems.append((label, "not in Page Catalog backend state (orphaned or stale state)"))
        else:
            labels.append(label)
    return labels, problems


# --------------------------------------------------------------------------- summary
def _walk_nodes(nodes):
    for node in nodes:
        yield node
        yield from _walk_nodes(node.get("children", []))


def _iter_inlines(inlines, prefix=""):
    for inline in inlines:
        yield prefix + inline["relation"], inline
        yield from _iter_inlines(inline.get("inlines", []), prefix + inline["relation"] + ".")


def summarize(state, population, problems):
    """Plain-text summary of the scaled extraction (read-only, derived from state)."""
    pages = state["pages"]
    out = [f"Page Guide population: {len(population)} (from Page Catalog admin_relevance: true)"]
    out += [f"  {label}" for label in population]
    out.append(f"Explicit exclusions/problems: {len(problems)}")
    out += [f"  {label}: {reason}" for label, reason in problems]

    classes = {}
    for label in population:
        surfaces = [("page", pages[label]["interface"])] + [
            (f"inline {name}", inline.get("interface", []))
            for name, inline in _iter_inlines(pages[label]["inlines"])]
        for where, interface in surfaces:
            for node in _walk_nodes(interface):
                if "panel_class" in node:
                    key = (node["type"], node["panel_class"], node.get("template"))
                    classes.setdefault(key, set()).add(f"{label} ({where})" if where != "page" else label)
    out.append("Panel classes beyond the standard Wagtail set (type | class | template | pages):")
    for (kind, cls, tpl), users in sorted(classes.items()):
        inline_users = sorted(u for u in users if "(inline" in u)
        out.append(f"  {kind} | {cls} | {tpl or '-'} | {len(users)} surface(s)"
                   + (f" incl. inline: {inline_users}" if inline_users else ""))

    out.append("Inline panels (page.relation -> child model | order/delete | min/max | child fields):")
    any_inline = False
    for label in population:
        for name, inline in _iter_inlines(pages[label]["inlines"]):
            any_inline = True
            fields = [f["name"] + ("*" if f.get("required") else "") for f in inline.get("fields", [])]
            out.append(
                f"  {label}.{name} -> {inline['child_model']} | "
                f"order={inline.get('can_order')} delete={inline.get('can_delete')} | "
                f"{inline['min_num']}/{inline['max_num']} | {fields}")
    if not any_inline:
        out.append("  none")
    out.append("  (* = required)")

    out.append("Manual-review indicators:")
    any_indicator = False
    for label in population:
        entry = pages[label]
        flags = {k: v for k, v in {**entry["validation"], **entry["automatic_behaviour"]}.items() if v}
        if flags:
            any_indicator = True
            out.append(f"  {label}: " + "; ".join(f"{k}={v}" for k, v in flags.items()))
    if not any_indicator:
        out.append("  none")

    out.append("Fields not accounted for by panels / admin form:")
    outside = [set(pages[label]["form_fields_outside_panels"]) for label in population]
    common = set.intersection(*outside) if outside else set()
    if common:
        out.append(f"  all {len(population)} pages: form fields outside panels: {sorted(common)}")
    any_gap = bool(common)
    for label in population:
        entry = pages[label]
        missing = [f["name"] for f in entry["fields"] if f.get("in_admin_form") is False]
        specific = sorted(set(entry["form_fields_outside_panels"]) - common)
        details = []
        if missing:
            details.append(f"panel field not in admin form: {missing}")
        if specific:
            details.append(f"form fields outside panels: {specific}")
        if entry["model_fields_not_in_admin_form"]:
            details.append(f"model fields not in admin form: {entry['model_fields_not_in_admin_form']}")
        for name, inline in _iter_inlines(entry["inlines"]):
            if inline.get("in_admin_form") is False:
                details.append(f"inline {name}: no formset in admin form")
            gaps = [f["name"] for f in inline.get("fields", []) if f.get("in_admin_form") is False]
            if gaps:
                details.append(f"inline {name}: panel field not in inline form: {gaps}")
            if inline.get("form_fields_outside_panels"):
                details.append(f"inline {name}: inline form fields outside panels: "
                               f"{inline['form_fields_outside_panels']}")
        if details:
            any_gap = True
            out.append(f"  {label}: " + " | ".join(details))
    if not any_gap:
        out.append("  none")
    return "\n".join(out) + "\n"
