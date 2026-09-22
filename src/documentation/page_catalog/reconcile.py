# src/documentation/page_catalog/reconcile.py
"""Backend ↔ catalog reconciliation. Pure functions over plain data."""
from dataclasses import dataclass, field

from .decisions import find_context
from .inventory import compare_snapshots, diff_structure


@dataclass
class Result:
    app_label: str
    pages: dict
    catalog: object
    missing: list = field(default_factory=list)        # backend type, no catalog entry
    orphaned: list = field(default_factory=list)       # catalog entry, no backend type
    incomplete: dict = field(default_factory=dict)     # label -> [problems]
    excluded: list = field(default_factory=list)       # admin_relevance: false
    open_reviews: list = field(default_factory=list)   # dicts
    snapshot: dict = None                              # None if no previous snapshot
    stale_snapshot: bool = False
    rename_candidates: list = field(default_factory=list)
    context: dict = field(default_factory=dict)        # label -> [(id, title)]
    decisions_source: str = None

    @property
    def blocking(self):
        return bool(self.missing or self.orphaned or self.incomplete)


def _class_name(label):
    return label.split(".", 1)[-1]


def _overlap(a, b):
    sa = set(a["parent_page_types"]) | set(a["subpage_types"])
    sb = set(b["parent_page_types"]) | set(b["subpage_types"])
    return len(sa & sb) / len(sa | sb) if sa | sb else 0.0


def reconcile(pages, catalog, app_label, previous_snapshot=None, decision_records=None,
              decisions_source=None):
    result = Result(app_label=app_label, pages=pages, catalog=catalog,
                    decisions_source=decisions_source)
    decision_records = decision_records or []
    backend = set(pages)
    entries = catalog.entries

    result.missing = sorted(backend - set(entries))
    result.orphaned = sorted(set(entries) - backend)
    result.incomplete = {k: v for k, v in sorted(catalog.problems.items()) if k in backend or k in entries}
    result.excluded = sorted(l for l in entries if l in backend and not catalog.relevant(l))

    previous_pages = (previous_snapshot or {}).get("pages")
    archive = (previous_snapshot or {}).get("structure_archive", {})
    if previous_pages is not None:
        result.snapshot = compare_snapshots(previous_pages, pages)
        result.stale_snapshot = any(v["status"] != "UNCHANGED" for v in result.snapshot.values())

    # Persistent reviews: reviewed_fingerprint vs current structural fingerprint.
    for label in sorted(backend & set(entries)):
        if not catalog.relevant(label) or label in catalog.problems:
            continue
        reviewed = entries[label].get("reviewed_fingerprint")
        current = pages[label]["fingerprint"]
        if reviewed == current:
            continue
        review = {"model": label, "reviewed": reviewed, "current": current}
        if not reviewed:
            review["reason"] = "not baselined"
        else:
            review["reason"] = "structure changed since review"
            old_structure = archive.get(label, {}).get(reviewed)
            review["changes"] = (
                diff_structure(old_structure, pages[label]["structure"]) if old_structure else None
            )
        result.open_reviews.append(review)

    # Possible renames: an orphaned entry and an uncatalogued type in the same run.
    for old in result.orphaned:
        old_record = (previous_pages or {}).get(old)
        for new in result.missing:
            evidence = []
            if old_record:
                score = _overlap(old_record["structure"], pages[new]["structure"])
                if score:
                    evidence.append(f"placement overlap {score:.0%}")
            both = [
                d for d in find_context(decision_records, [_class_name(old)], limit=20)
                if d in find_context(decision_records, [_class_name(new)], limit=20)
            ]
            evidence += [f"{i} — {t}" for i, t in both[:2]]
            result.rename_candidates.append({"old": old, "new": new, "evidence": evidence})

    # Design context for everything a human must look at.
    needs_context = set(result.missing) | set(result.orphaned) | {
        r["model"] for r in result.open_reviews if r["reason"] != "not baselined"
    }
    for label in sorted(needs_context):
        names = [_class_name(label)] + [
            _class_name(p) for p in (entries.get(label, {}).get("previous_models") or [])
        ]
        result.context[label] = find_context(decision_records, names)
    return result