# src/documentation/screens/spec.py
"""
Guide screenshots: the shot list (shots.yaml) and how guides refer to it.

Pure Python + PyYAML, no Django: imported by the guide app (admin_views,
build_admin_guide) and by capture.py, which runs outside the container.

    shots.yaml   accounts, scenes (demo content), shots (pictures)
    references   ![Alt text](shot:S1-01) in any guide Markdown or guidance
    pictures     ../static/documentation/screens/<id>.png (committed)
"""
import re
from pathlib import Path

import yaml

SCREENS_DIR = Path(__file__).resolve().parent
APP_ROOT = SCREENS_DIR.parent
SHOTS_FILE = SCREENS_DIR / "shots.yaml"
LOCAL_DIR = SCREENS_DIR / "local"                       # git-ignored: passwords, page ids
MEDIA_DIR = SCREENS_DIR / "media"                       # demo images used by scenes
ANONYMOUS = "anonymous"                                 # shot account: not signed in
SITES = ("admin", "frontend")
PNG_DIR = APP_ROOT / "static" / "documentation" / "screens"
STATIC_PREFIX = "documentation/screens/"

SHOT_REF_RE = re.compile(r"!\[([^\]]*)\]\(shot:([A-Za-z0-9][A-Za-z0-9-]*)\)")
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]*$")

TOP_KEYS = {"display_host", "local_hosts", "viewport", "accounts", "scenes", "shots"}
ACCOUNT_KEYS = {"username", "email", "superuser", "first_name", "last_name"}
SCENE_KEYS = {"account", "extends", "member_page", "images", "pages"}
IMAGE_KEYS = {"key", "file", "title", "existing"}
MEMBER_PAGE_KEYS = {"title", "fields", "publish"}
PAGE_KEYS = {"key", "type", "parent", "title", "slug", "live", "fields"}
COPY_KEYS = {"copy_of", "parent", "copies"}
COPY_ITEM_KEYS = {"key", "title", "slug", "live", "fields"}
SHOT_KEYS = {"title", "alt", "account", "site", "scene", "open", "steps", "crop", "margin",
             "highlight", "hide", "draft"}
STEP_KINDS = {"sign_in", "click", "click_if", "fill", "type", "select", "hover", "wait_for", "scroll_to", "press", "wait"}

# Guide sources that may contain shot references.
REFERENCE_GLOBS = [
    "wagtail/adapted/*.md",
    "page_guides/guidance/**/*.md",
    "page_guides/guidance/**/*.yaml",
    "navigation.yaml",
    "getting_started/**/*.md",
]


class ShotSpecError(Exception):
    pass


def png_path(shot_id):
    return PNG_DIR / f"{shot_id}.png"


def load(path=SHOTS_FILE):
    try:
        data = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError) as exc:
        raise ShotSpecError(f"{path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ShotSpecError(f"{path}: expected a mapping")
    data.setdefault("accounts", {})
    data.setdefault("scenes", {})
    data.setdefault("shots", {})
    return data


def _unknown(where, mapping, allowed, errors):
    if not isinstance(mapping, dict):
        errors.append(f"{where}: expected a mapping")
        return False
    extra = set(mapping) - allowed
    if extra:
        errors.append(f"{where}: unknown keys {sorted(extra)}")
    return True


def scene_order(spec, name, _seen=None):
    """The scene's own name preceded by everything it extends, depth first."""
    _seen = _seen or []
    if name in _seen:
        raise ShotSpecError(f"scenes.{name}: `extends` loops back to itself")
    order = []
    for parent in spec["scenes"][name].get("extends") or []:
        for item in scene_order(spec, parent, _seen + [name]):
            if item not in order:
                order.append(item)
    return order + [name]


def validate(spec):
    """Structural problems in shots.yaml, as a list of messages (empty = valid)."""
    errors = []
    _unknown("shots.yaml", spec, TOP_KEYS, errors)
    accounts = spec["accounts"]
    for name, acc in accounts.items():
        if _unknown(f"accounts.{name}", acc, ACCOUNT_KEYS, errors) and not acc.get("username"):
            errors.append(f"accounts.{name}: missing username")

    for name, scene in spec["scenes"].items():
        where = f"scenes.{name}"
        if not _unknown(where, scene, SCENE_KEYS, errors):
            continue
        if scene.get("account") not in accounts:
            errors.append(f"{where}: account {scene.get('account')!r} is not under accounts")
        for parent in scene.get("extends") or []:
            if parent not in spec["scenes"]:
                errors.append(f"{where}: extends unknown scene {parent!r}")
        try:
            keys = {"member"}
            for other in scene_order(spec, name):
                keys |= {i.get("key") for i in spec["scenes"][other].get("images") or [] if isinstance(i, dict)}
            for other in scene_order(spec, name)[:-1]:
                keys |= {p.get("key") for p in spec["scenes"][other].get("pages") or []}
                keys |= {c.get("key") for p in spec["scenes"][other].get("pages") or []
                         for c in p.get("copies") or [] if isinstance(c, dict)}
        except (ShotSpecError, KeyError) as exc:
            errors.append(str(exc))
            continue
        for i, image in enumerate(scene.get("images") or []):
            if _unknown(f"{where}.images[{i}]", image, IMAGE_KEYS, errors):
                if not image.get("key"):
                    errors.append(f"{where}.images[{i}]: missing key")
                if bool(image.get("file")) == bool(image.get("existing")):
                    errors.append(f"{where}.images[{i}]: give either file (screens/media) or existing (an image title)")
        if scene.get("member_page") is not None:
            _unknown(f"{where}.member_page", scene["member_page"], MEMBER_PAGE_KEYS, errors)
        for i, page in enumerate(scene.get("pages") or []):
            pwhere = f"{where}.pages[{i}]"
            if isinstance(page, dict) and "copy_of" in page:
                if not _unknown(pwhere, page, COPY_KEYS, errors):
                    continue
                if page["copy_of"] not in keys:
                    errors.append(f"{pwhere}: copy_of {page['copy_of']!r} is not an earlier page key")
                if page.get("parent") and page["parent"] not in keys:
                    errors.append(f"{pwhere}: parent {page['parent']!r} is not an earlier page key")
                if not page.get("copies"):
                    errors.append(f"{pwhere}: `copies` must list at least one copy")
                for j, copy in enumerate(page.get("copies") or []):
                    if _unknown(f"{pwhere}.copies[{j}]", copy, COPY_ITEM_KEYS, errors):
                        if not copy.get("title"):
                            errors.append(f"{pwhere}.copies[{j}]: missing title")
                        if copy.get("key"):
                            keys.add(copy["key"])
                continue
            if not _unknown(pwhere, page, PAGE_KEYS, errors):
                continue
            for required in ("key", "type", "title"):
                if not page.get(required):
                    errors.append(f"{pwhere}: missing {required}")
            if page.get("parent", "member") not in keys:
                errors.append(f"{pwhere}: parent {page.get('parent')!r} is not an earlier page key")
            if page.get("key") in keys:
                errors.append(f"{pwhere}: duplicate key {page['key']!r}")
            keys.add(page.get("key"))

    for shot_id, shot in spec["shots"].items():
        where = f"shots.{shot_id}"
        if not ID_RE.match(str(shot_id)):
            errors.append(f"{where}: ids use letters, digits and hyphens only")
        if not _unknown(where, shot, SHOT_KEYS, errors):
            continue
        for required in ("title", "alt", "account", "open"):
            if not shot.get(required):
                errors.append(f"{where}: missing {required}")
        if shot.get("site", "admin") not in SITES:
            errors.append(f"{where}: site must be one of {list(SITES)}")
        if shot.get("account") and shot["account"] != ANONYMOUS and shot["account"] not in accounts:
            errors.append(f"{where}: account {shot['account']!r} is not under accounts")
        if shot.get("scene") and shot["scene"] not in spec["scenes"]:
            errors.append(f"{where}: scene {shot['scene']!r} is not under scenes")
        for i, step in enumerate(shot.get("steps") or []):
            if not isinstance(step, dict) or len(step) != 1 or next(iter(step)) not in STEP_KINDS:
                errors.append(f"{where}.steps[{i}]: expected one of {sorted(STEP_KINDS)}")
        for key in ("highlight", "hide"):
            if not isinstance(shot.get(key) or [], list):
                errors.append(f"{where}: `{key}` must be a list of selectors")
    return errors


def find_references(app_root=APP_ROOT):
    """{shot id: [files referring to it]} across the guide's sources."""
    refs = {}
    for pattern in REFERENCE_GLOBS:
        for path in sorted(Path(app_root).glob(pattern)):
            text = path.read_text(encoding="utf-8")
            for _alt, shot_id in SHOT_REF_RE.findall(text):
                refs.setdefault(shot_id, []).append(path.relative_to(app_root).as_posix())
    return refs


def check(spec, app_root=APP_ROOT, png_dir=PNG_DIR):
    """
    (errors, notes) for the build:
      errors: invalid shots.yaml; a guide refers to an unknown shot; a shot used
              by a guide has no picture; a finished (non-draft) shot no guide uses.
      notes:  draft shots, and draft shots still without a picture.
    """
    errors = validate(spec)
    notes = []
    shots = spec["shots"]
    refs = find_references(app_root)
    for shot_id, files in sorted(refs.items()):
        if shot_id not in shots:
            errors.append(f"{', '.join(sorted(set(files)))}: unknown shot {shot_id!r}")
        elif not (Path(png_dir) / f"{shot_id}.png").exists():
            errors.append(f"shot {shot_id} is used by {', '.join(sorted(set(files)))} "
                          "but has no picture; run capture.py")
    for shot_id, shot in sorted(shots.items()):
        if shot.get("draft"):
            missing = "" if (Path(png_dir) / f"{shot_id}.png").exists() else ", no picture yet"
            notes.append(f"shot {shot_id} is a draft{missing}")
        elif shot_id not in refs:
            errors.append(f"shot {shot_id} is not used by any guide; use it, mark it `draft: true`, or remove it")
    on_disk = {p.stem for p in Path(png_dir).glob("*.png")} if Path(png_dir).exists() else set()
    for stray in sorted(on_disk - set(shots)):
        errors.append(f"picture {stray}.png has no entry in shots.yaml; remove it")
    return errors, notes
