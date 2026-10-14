# src/documentation/navigation.py
"""
The Administrator Guide's structure (navigation.yaml): loading, validation and
resolution into concrete entries. Pure Python; URLs are added by admin_views.
"""
import json
from pathlib import Path

import yaml

APP_ROOT = Path(__file__).resolve().parent
NAV_FILE = APP_ROOT / "navigation.yaml"
GUIDES_DIR = APP_ROOT / "page_guides" / "assembled"
WAGTAIL_DIR = APP_ROOT / "wagtail" / "adapted"
STORIES_DIR = APP_ROOT / "getting_started"
SECTION_KEYS = {"key", "title", "intro", "groups"}
GROUP_KEYS = {"title", "open", "items"}
KINDS = {"wagtail", "page", "pages", "shared", "story"}


class NavigationError(Exception):
    pass


def read_h1(path):
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return Path(path).stem


def load(path=NAV_FILE):
    try:
        data = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError) as exc:
        raise NavigationError(f"{path}: {exc}") from exc
    sections = data.get("sections")
    if not isinstance(sections, list):
        raise NavigationError(f"{path}: expected a `sections:` list")
    return sections


def page_manifest(guides_dir=GUIDES_DIR):
    try:
        return json.loads((Path(guides_dir) / "pages.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _item(raw):
    """("planned", title) or (kind, value)."""
    if isinstance(raw, dict) and set(raw) == {"planned"}:
        return "planned", str(raw["planned"])
    kind, sep, value = str(raw).partition(":")
    return (kind, value) if sep else (None, str(raw))


def resolve(sections, guides_dir=GUIDES_DIR, wagtail_dir=WAGTAIL_DIR, stories_dir=STORIES_DIR):
    """Sections with concrete entries: {"kind", "slug", "title"}; unknown items are skipped."""
    guides_dir, wagtail_dir, stories_dir = Path(guides_dir), Path(wagtail_dir), Path(stories_dir)
    manifest = page_manifest(guides_dir)
    resolved = []
    for section in sections:
        groups = []
        for group in section.get("groups") or []:
            entries = []
            for raw in group.get("items") or []:
                kind, value = _item(raw)
                if kind == "wagtail" and (wagtail_dir / f"{value}.md").is_file():
                    entries.append({"kind": "wagtail", "slug": value, "title": read_h1(wagtail_dir / f"{value}.md")})
                elif kind == "page" and value in manifest:
                    entries.append({"kind": "page", "slug": value, "title": manifest[value]["title"]})
                elif kind == "pages":
                    pages = [(p["title"], slug) for slug, p in manifest.items() if p.get("tier") == value]
                    entries += [{"kind": "page", "slug": slug, "title": title} for title, slug in sorted(pages)]
                elif kind == "shared" and (guides_dir / "shared" / f"{value}.md").is_file():
                    entries.append({"kind": "shared", "slug": value,
                                    "title": read_h1(guides_dir / "shared" / f"{value}.md")})
                elif kind == "story" and (stories_dir / f"{value}.md").is_file():
                    entries.append({"kind": "story", "slug": value, "title": read_h1(stories_dir / f"{value}.md")})
                elif kind == "planned":
                    entries.append({"kind": "planned", "slug": None, "title": value})
            groups.append({"title": group.get("title"), "open": bool(group.get("open")), "entries": entries})
        resolved.append({"key": section["key"], "title": section["title"],
                         "intro": section.get("intro") or "", "groups": groups})
    return resolved


def validate(sections, guides_dir=GUIDES_DIR, wagtail_dir=WAGTAIL_DIR, stories_dir=STORIES_DIR):
    """List of problems: unknown keys or items, duplicates, guides missing from the navigation."""
    guides_dir, wagtail_dir, stories_dir = Path(guides_dir), Path(wagtail_dir), Path(stories_dir)
    manifest = page_manifest(guides_dir)
    errors, seen_keys, listed = [], set(), set()
    if not manifest:
        errors.append(f"{guides_dir}/pages.json missing or empty; run render_page_guides")
    for n, section in enumerate(sections, 1):
        where = f"section {n} ({section.get('key', '?')})"
        if not isinstance(section, dict):
            errors.append(f"{where}: expected a mapping")
            continue
        if set(section) - SECTION_KEYS:
            errors.append(f"{where}: unknown keys {sorted(set(section) - SECTION_KEYS)}")
        for key in ("key", "title", "intro"):
            if not section.get(key):
                errors.append(f"{where}: missing `{key}`")
        if section.get("key") in seen_keys:
            errors.append(f"{where}: duplicate key")
        seen_keys.add(section.get("key"))
        for group in section.get("groups") or []:
            if set(group) - GROUP_KEYS:
                errors.append(f"{where}: group has unknown keys {sorted(set(group) - GROUP_KEYS)}")
            for raw in group.get("items") or []:
                kind, value = _item(raw)
                ok = (
                    kind == "planned"
                    or (kind == "wagtail" and (wagtail_dir / f"{value}.md").is_file())
                    or (kind == "page" and value in manifest)
                    or (kind == "pages" and any(p.get("tier") == value for p in manifest.values()))
                    or (kind == "shared" and (guides_dir / "shared" / f"{value}.md").is_file())
                    or (kind == "story" and (stories_dir / f"{value}.md").is_file())
                )
                if not ok:
                    errors.append(f"{where}: unknown item {raw!r}")
                    continue
                if kind == "pages":
                    listed |= {("page", s) for s, p in manifest.items() if p.get("tier") == value}
                elif kind != "planned":
                    if (kind, value) in listed:
                        errors.append(f"{where}: {raw!r} listed twice")
                    listed.add((kind, value))
    missing = sorted(s for s in manifest if ("page", s) not in listed)
    if missing:
        errors.append(f"page guides not in the navigation: {', '.join(missing)}")
    if wagtail_dir.is_dir():
        missing_units = sorted(p.stem for p in wagtail_dir.glob("*.md") if ("wagtail", p.stem) not in listed)
        if missing_units:
            errors.append(f"Wagtail-basics units not in the navigation: {', '.join(missing_units)}")
    if stories_dir.is_dir():
        missing_stories = sorted(p.stem for p in stories_dir.glob("*.md") if ("story", p.stem) not in listed)
        if missing_stories:
            errors.append(f"Getting started stories not in the navigation: {', '.join(missing_stories)}")
    return errors
