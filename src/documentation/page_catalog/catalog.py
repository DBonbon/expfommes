# src/documentation/page_catalog/catalog.py
"""catalog.yaml: loading, validation, and the single machine write (reviewed_fingerprint)."""
import re
from dataclasses import dataclass, field

import yaml

HUMAN_KEYS = {"name", "category", "purpose", "choose_when", "do_not_choose_when", "compare_with"}
MACHINE_KEYS = {"reviewed_fingerprint"}
CONTROL_KEYS = {"model", "admin_relevance", "previous_models"}
KNOWN_KEYS = HUMAN_KEYS | MACHINE_KEYS | CONTROL_KEYS
REQUIRED_FOR_RELEVANT = ("name", "purpose", "choose_when")


class CatalogFormatError(Exception):
    """The file cannot be used at all (bad YAML, wrong top-level shape)."""


class CatalogWriteError(Exception):
    """A surgical fingerprint write could not be applied safely."""


@dataclass
class Catalog:
    entries: dict = field(default_factory=dict)       # label -> entry dict
    problems: dict = field(default_factory=dict)      # label -> [blocking problems]
    warnings: list = field(default_factory=list)      # non-blocking
    exists: bool = True

    def relevant(self, label):
        return self.entries[label].get("admin_relevance", True) is not False


def _empty(value):
    return value is None or (isinstance(value, (str, list)) and not value) or (
        isinstance(value, str) and not value.strip()
    )


def parse_catalog(text):
    try:
        data = yaml.safe_load(text) if text.strip() else {"pages": []}
    except yaml.YAMLError as exc:
        raise CatalogFormatError(f"catalog.yaml is not valid YAML: {exc}") from exc
    if not isinstance(data, dict) or not isinstance(data.get("pages", []), list):
        raise CatalogFormatError("catalog.yaml must be a mapping with a `pages:` list.")

    catalog = Catalog()
    for index, entry in enumerate(data.get("pages") or []):
        if not isinstance(entry, dict) or not isinstance(entry.get("model"), str):
            raise CatalogFormatError(f"pages[{index}] has no `model:` string.")
        label = entry["model"].strip()
        if label in catalog.entries:
            catalog.problems.setdefault(label, []).append("duplicate catalog entry")
            continue
        catalog.entries[label] = entry

        relevance = entry.get("admin_relevance", True)
        if not isinstance(relevance, bool):
            catalog.problems.setdefault(label, []).append("admin_relevance must be true or false")
        unknown = sorted(set(entry) - KNOWN_KEYS)
        if unknown:
            catalog.warnings.append(f"{label}: unknown keys {unknown} (typo?)")
        if relevance is not False:
            missing = [k for k in REQUIRED_FOR_RELEVANT if _empty(entry.get(k))]
            if missing:
                catalog.problems.setdefault(label, []).append(
                    "incomplete definition, missing: " + ", ".join(missing)
                )
            if _empty(entry.get("category")):
                catalog.warnings.append(f"{label}: no `category`")
        for key in ("choose_when", "do_not_choose_when", "compare_with", "previous_models"):
            if key in entry and entry[key] is not None and not isinstance(entry[key], list):
                catalog.problems.setdefault(label, []).append(f"`{key}` must be a list")
    return catalog


def load_catalog(path):
    if not path.exists():
        catalog = Catalog(exists=False)
        catalog.warnings.append(f"{path} does not exist yet; treating the catalog as empty.")
        return catalog
    return parse_catalog(path.read_text(encoding="utf-8"))


def check_references(catalog, backend_labels):
    """Warn about compare_with / previous_models naming unknown or odd models."""
    for label, entry in catalog.entries.items():
        for target in entry.get("compare_with") or []:
            if target not in backend_labels:
                catalog.warnings.append(f"{label}: compare_with {target} is not a current page type")
        for old in entry.get("previous_models") or []:
            if old in backend_labels:
                catalog.warnings.append(f"{label}: previous_models {old} still exists in the backend")


# --------------------------------------------------------------------------- #
# Surgical write
# --------------------------------------------------------------------------- #

def _entry_bounds(lines, label):
    pattern = re.compile(
        r"^(?P<indent>\s*)-\s+(?P<key>model:\s*)[\"']?" + re.escape(label) + r"[\"']?\s*(#.*)?$"
    )
    for start, line in enumerate(lines):
        match = pattern.match(line.rstrip("\r\n"))
        if not match:
            continue
        indent = len(match.group("indent"))
        key_col = match.start("key")
        end = len(lines)
        for j in range(start + 1, len(lines)):
            stripped = lines[j].strip()
            if not stripped or stripped.startswith("#"):
                continue
            if len(lines[j]) - len(lines[j].lstrip(" ")) <= indent:
                end = j
                break
        return start, end, key_col
    raise CatalogWriteError(
        f"Could not locate a block-style entry `- model: {label}` in catalog.yaml "
        "(the `model:` key must be the first key of the entry)."
    )


def set_reviewed_fingerprint(text, label, value):
    """Return new text with only `reviewed_fingerprint` of `label` set; verifies the result."""
    lines = text.splitlines(keepends=True)
    start, end, key_col = _entry_bounds(lines, label)
    newline = "\r\n" if lines[start].endswith("\r\n") else "\n"
    new_line = f'{" " * key_col}reviewed_fingerprint: "{value}"{newline}'
    key_re = re.compile(r"^ {%d}reviewed_fingerprint:" % key_col)

    for j in range(start + 1, end):
        if key_re.match(lines[j]):
            lines[j] = new_line
            break
    else:
        if not lines[start].endswith(("\n", "\r\n")):
            lines[start] += newline
        lines.insert(start + 1, new_line)
    new_text = "".join(lines)

    # Verify: exactly one key of one entry changed, everything else identical.
    before = yaml.safe_load(text)["pages"]
    after = yaml.safe_load(new_text)["pages"]
    strip = lambda e: {k: v for k, v in e.items() if k != "reviewed_fingerprint"}  # noqa: E731
    ok = len(before) == len(after) and all(strip(a) == strip(b) for a, b in zip(before, after))
    target = [e for e in after if e.get("model") == label]
    if not ok or len(target) != 1 or target[0].get("reviewed_fingerprint") != value:
        raise CatalogWriteError(f"Refusing to write: fingerprint edit for {label} would alter other content.")
    return new_text