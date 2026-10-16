# src/documentation/page_guides/guidance.py
"""Human guidance layer: loading and validation against the real Page Guide state."""
from dataclasses import dataclass, field
from pathlib import Path

import yaml

GUIDANCE_DIR = Path(__file__).resolve().parent / "guidance"
PAGE_KEYS = {"model", "tier", "fields", "inlines", "tabs", "notes"}
FIELD_KEYS = {"text", "see"}
TAB_KEYS = {"see"}
UNIT_KEYS = {"title", "summary", "status"}
TIERS = ("content", "governance", "advanced")   # guide sidebar sections (admin_views.TIER_LABEL)


class GuidanceError(Exception):
    pass


@dataclass
class Guidance:
    shared: dict = field(default_factory=dict)   # id -> unit
    pages: dict = field(default_factory=dict)    # model label -> page guidance


def _load_yaml(path):
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as exc:
        raise GuidanceError(f"{path}: invalid YAML: {exc}") from exc
    if not isinstance(data, dict):
        raise GuidanceError(f"{path}: expected a mapping")
    return data


def load_guidance(directory=GUIDANCE_DIR):
    directory = Path(directory)
    guidance = Guidance()
    shared_path = directory / "shared.yaml"
    if shared_path.exists():
        guidance.shared = _load_yaml(shared_path).get("units") or {}
    for uid, unit in guidance.shared.items():          # human text of a unit: shared/<id>.md
        body = directory / "shared" / f"{uid}.md"
        if isinstance(unit, dict) and body.is_file():
            unit["_body"] = body.read_text(encoding="utf-8")
    for path in sorted((directory / "pages").glob("*.yaml")):
        data = _load_yaml(path)
        label = data.get("model")
        if not isinstance(label, str):
            raise GuidanceError(f"{path}: missing `model:`")
        if label in guidance.pages:
            raise GuidanceError(f"{path}: duplicate guidance for {label}")
        data["_path"] = path.name
        guidance.pages[label] = data
    return guidance


def _check_refs(refs, where, guidance, catalog_state, errors):
    if not isinstance(refs, list):
        errors.append(f"{where}: `see` must be a list")
        return
    for ref in refs:
        kind, _, target = str(ref).partition(":")
        if kind == "shared" and target in guidance.shared:
            continue
        if kind == "page" and target in catalog_state.get("pages", {}):
            continue
        errors.append(f"{where}: unresolved reference {ref!r}")


def validate_guidance(guidance, guide_state, catalog_state):
    """Every reference in human guidance must point at something real. Raises GuidanceError."""
    errors = []
    for uid, unit in guidance.shared.items():
        unknown = set(unit) - UNIT_KEYS - {"_body"}
        if unknown:
            errors.append(f"shared.{uid}: unknown keys {sorted(unknown)}")
        if not unit.get("title"):
            errors.append(f"shared.{uid}: missing title")
        if unit.get("status") != "planned" and not unit.get("summary"):
            errors.append(f"shared.{uid}: missing summary")

    for label, page in guidance.pages.items():
        where = page["_path"]
        entry = guide_state.get("pages", {}).get(label)
        if entry is None:
            errors.append(f"{where}: {label} is not in the Page Guide state")
            continue
        unknown = set(page) - PAGE_KEYS - {"_path"}
        if unknown:
            errors.append(f"{where}: unknown keys {sorted(unknown)}")
        if page.get("tier") not in TIERS:
            errors.append(f"{where}: `tier` must be one of {', '.join(TIERS)}")
        field_names = {f["name"] for f in entry["fields"]}
        tab_names = {t.get("heading") for t in entry["interface"]}
        for name, spec in (page.get("fields") or {}).items():
            if name not in field_names:
                errors.append(f"{where}: field {name!r} is not on the {label} editing surface")
                continue
            if set(spec) - FIELD_KEYS:
                errors.append(f"{where}: fields.{name}: unknown keys {sorted(set(spec) - FIELD_KEYS)}")
            if "see" in spec:
                _check_refs(spec["see"], f"{where}: fields.{name}", guidance, catalog_state, errors)
        for heading, spec in (page.get("tabs") or {}).items():
            if heading not in tab_names:
                errors.append(f"{where}: tab {heading!r} is not on the {label} editing surface")
                continue
            if set(spec) - TAB_KEYS:
                errors.append(f"{where}: tabs.{heading}: unknown keys {sorted(set(spec) - TAB_KEYS)}")
            if "see" in spec:
                _check_refs(spec["see"], f"{where}: tabs.{heading}", guidance, catalog_state, errors)
        inline_names = {i["relation"] for i in entry.get("inlines", [])}
        for name, spec in (page.get("inlines") or {}).items():
            if name not in inline_names:
                errors.append(f"{where}: inline {name!r} is not on the {label} editing surface")
                continue
            if set(spec) - FIELD_KEYS:
                errors.append(f"{where}: inlines.{name}: unknown keys {sorted(set(spec) - FIELD_KEYS)}")
            if "see" in spec:
                _check_refs(spec["see"], f"{where}: inlines.{name}", guidance, catalog_state, errors)
        if not isinstance(page.get("notes") or [], list):
            errors.append(f"{where}: `notes` must be a list")
    if errors:
        raise GuidanceError("Guidance validation failed:\n  " + "\n  ".join(errors))
