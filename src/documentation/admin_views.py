"""
src/documentation/admin_views.py

Read-only admin views for the Fommes Administrator Guide. Two content
sources, both pre-written Markdown:
  - page_guides/assembled/  (Item 3: what to fill in on each page type)
  - wagtail/adapted/        (Item 1: generic Wagtail operations)

Navigation is organized by USER JOURNEY, not by content-modeling category:

  Get started  -> everyone, first session (Dashboard/navigation)
  Content      -> everyday editors: page mechanics + the 11 content page types
  Governance    -> GovUnit administrators: the 10 governance page types
  Advanced     -> once-familiar users: Snippets, Users & permissions,
                  Accessibility, and the one site-general page (Authors)

This mapping (WAGTAIL_UNIT_TIER / PAGE_TIER below) is deliberately
maintained by hand, not derived from the Page Catalog's category field —
the Page Catalog's categories (editorial/governance/etc.) reflect content
modeling, not what a new admin needs to see first.

Rendered as a standalone page (see templates/documentation/_base_guide.html
— does not extend wagtailadmin/base.html), opened in a new tab from the
admin menu, the same way Wagtail's own "Help -> Editor Guide" link works.

Registered under Wagtail's own admin URL/menu hooks (see wagtail_hooks.py
in this same app), so they inherit Wagtail's existing login/staff check
automatically — no separate permission decorator needed here.
"""
import re
from pathlib import Path

import markdown
from django.apps import apps
from django.http import Http404
from django.shortcuts import render
from django.urls import reverse
from django.utils.safestring import mark_safe

APP_ROOT = Path(apps.get_app_config("documentation").path)
GUIDES_DIR = APP_ROOT / "page_guides" / "assembled"
WAGTAIL_DIR = APP_ROOT / "wagtail" / "adapted"

IMAGE_REF_RE = re.compile(r'!\[([^\]]*)\]\(wagtail-image:(\d+)\)')
MD_EXTENSIONS = ["tables", "fenced_code"]

DOC_IMAGES_COLLECTION_NAME = "Documentation"
DOC_IMAGE_RENDITION = "width-1000"
DOC_IMAGE_THUMB_RENDITION = "max-165x165"

# ---------------------------------------------------------------------------
# Journey tiers
# ---------------------------------------------------------------------------
TIER_ORDER = ["get_started", "content", "governance", "advanced"]
TIER_LABEL = {
    "get_started": "Get started",
    "content": "Content",
    "governance": "Governance",
    "advanced": "Advanced",
}
TIER_DESCRIPTION = {
    "content": "The page types and everyday tools you'll use to publish and manage content.",
    "governance": "Governance records, for administrators managing a Governmental Unit.",
    "advanced": "Shared resources, users, and accessibility, once you're comfortable with the basics.",
}

# Fixed reading order within Item 1 (not alphabetical — a guided sequence).
WAGTAIL_UNIT_ORDER = [
    "getting-started", "navigation", "pages", "page-status", "history",
    "page-actions", "images", "documents", "snippets", "users-permissions",
    "accessibility",
]
WAGTAIL_UNIT_TIER = {
    "getting-started": "get_started",
    "navigation": "get_started",
    "pages": "content",
    "page-status": "content",
    "history": "content",
    "page-actions": "content",
    "images": "content",
    "documents": "content",
    "snippets": "advanced",
    "users-permissions": "advanced",
    "accessibility": "advanced",
}

# Page Guide -> tier. All 22 pages, hand-mapped (not derived from the Page
# Catalog's category field — see module docstring).
PAGE_TIER = {
    "section-landing": "content", "author": "content", "article": "content",
    "section-content": "content", "section-index": "content", "topic": "content",
    "project": "content", "tool": "content", "fendapp": "content",
    "fictionary-index": "content", "fictionary": "content",
    "govunit-index": "governance", "govunit": "governance", "domain": "governance",
    "policy-index": "governance", "policy": "governance", "decision": "governance",
    "mandate": "governance", "specification-index": "governance",
    "specification": "governance", "initiative": "governance",
    "authors": "advanced",
}

BREADCRUMB_TIER = TIER_LABEL  # same labels double as breadcrumb section names

# Manual cross-section alias: Item 1's prose mentions "Page Type Guide" as a
# forward reference to what is, in this implementation, the Page Guides
# section (now spread across the Content/Governance/Advanced tiers).
WAGTAIL_MANUAL_ALIASES = {
    "Page Type Guide": "documentation_guide_index",
}


def _read_h1(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def _entry_url(kind: str, slug: str) -> str:
    if kind == "wagtail":
        if slug == "getting-started":
            return reverse("documentation_guide_index")
        return reverse("documentation_wagtail_detail", args=[slug])
    return reverse("documentation_guide_detail", args=[slug])


def _wagtail_entries_for_tier(tier: str, current_kind: str, current_slug: str):
    entries = []
    for slug in WAGTAIL_UNIT_ORDER:
        if WAGTAIL_UNIT_TIER.get(slug) != tier:
            continue
        path = WAGTAIL_DIR / f"{slug}.md"
        if not path.is_file():
            continue
        entries.append({
            "kind": "wagtail",
            "slug": slug,
            "title": _read_h1(path),
            "url": _entry_url("wagtail", slug),
            "active": current_kind == "wagtail" and slug == current_slug,
        })
    return entries


def _page_entries_for_tier(tier: str, current_kind: str, current_slug: str):
    entries = []
    if not GUIDES_DIR.is_dir():
        return entries
    for md in sorted(GUIDES_DIR.glob("*.md")):
        if md.stem == "index":
            continue
        if PAGE_TIER.get(md.stem) != tier:
            continue
        entries.append({
            "kind": "page",
            "slug": md.stem,
            "title": _read_h1(md),
            "url": _entry_url("page", md.stem),
            "active": current_kind == "page" and md.stem == current_slug,
        })
    entries.sort(key=lambda e: e["title"])
    return entries


def _build_nav_tree(current_kind: str = None, current_slug: str = None):
    """
    Builds the full sidebar: 4 tiers in journey order, each with one or two
    subgroups. "Content" is the only tier with two subgroups (Basics = page
    mechanics, Page types = the 11 content pages) since it's the tier with
    the most material; the others are flat.
    """
    tree = []

    get_started = _wagtail_entries_for_tier("get_started", current_kind, current_slug)
    if get_started:
        tree.append({
            "key": "get_started",
            "label": TIER_LABEL["get_started"],
            "subgroups": [{"label": None, "entries": get_started}],
        })

    content_basics = _wagtail_entries_for_tier("content", current_kind, current_slug)
    content_pages = _page_entries_for_tier("content", current_kind, current_slug)
    content_subgroups = []
    if content_basics:
        content_subgroups.append({"label": "Basics", "entries": content_basics})
    if content_pages:
        content_subgroups.append({"label": "Page types", "entries": content_pages})
    if content_subgroups:
        tree.append({"key": "content", "label": TIER_LABEL["content"], "subgroups": content_subgroups})

    governance_pages = _page_entries_for_tier("governance", current_kind, current_slug)
    if governance_pages:
        tree.append({
            "key": "governance",
            "label": TIER_LABEL["governance"],
            "subgroups": [{"label": None, "entries": governance_pages}],
        })

    advanced_entries = (
        _wagtail_entries_for_tier("advanced", current_kind, current_slug)
        + _page_entries_for_tier("advanced", current_kind, current_slug)
    )
    advanced_entries.sort(key=lambda e: e["title"])
    if advanced_entries:
        tree.append({
            "key": "advanced",
            "label": TIER_LABEL["advanced"],
            "subgroups": [{"label": None, "entries": advanced_entries}],
        })

    for tier in tree:
        tier["has_active"] = any(
            e["active"] for sg in tier["subgroups"] for e in sg["entries"]
        )
    return tree


def _flatten_nav_tree(nav_tree):
    flat = []
    for tier in nav_tree:
        for subgroup in tier["subgroups"]:
            flat.extend(subgroup["entries"])
    return flat


def _prev_next(current_kind: str, current_slug: str):
    """Prev/Next across the ENTIRE tree in display order: Get started ->
    Content (Basics then Page types) -> Governance -> Advanced."""
    flat = _flatten_nav_tree(_build_nav_tree())
    for i, item in enumerate(flat):
        if item["kind"] == current_kind and item["slug"] == current_slug:
            prev_item = flat[i - 1] if i > 0 else None
            next_item = flat[i + 1] if i < len(flat) - 1 else None
            prev = {"title": prev_item["title"], "url": prev_item["url"]} if prev_item else None
            nxt = {"title": next_item["title"], "url": next_item["url"]} if next_item else None
            return prev, nxt
    return None, None


def _build_landing_cards():
    """Landing page card grid: one card per tier below Get started (which
    is where the landing page itself already lives)."""
    nav_tree = _build_nav_tree()
    by_key = {t["key"]: t for t in nav_tree}
    cards = []
    for key in ["content", "governance", "advanced"]:
        tier = by_key.get(key)
        if not tier:
            continue
        entries = _flatten_nav_tree([tier])
        if not entries:
            continue
        first = min(entries, key=lambda e: e["title"])
        cards.append({
            "title": tier["label"],
            "url": first["url"],
            "description": TIER_DESCRIPTION.get(key, ""),
            "count": len(entries),
        })
    return cards


def _wagtail_title_to_slug():
    mapping = {}
    for slug in WAGTAIL_UNIT_ORDER:
        path = WAGTAIL_DIR / f"{slug}.md"
        if path.is_file():
            mapping[_read_h1(path)] = slug
    return mapping


def _resolve_images(md_text: str) -> str:
    """
    Replace ![alt](wagtail-image:<id>) with that CustomImage's current
    rendition URL. Falls back to a visible marker rather than crashing or
    silently breaking if the ID doesn't resolve (deleted image, typo).
    """
    from customimage.models import CustomImage

    def _sub(match):
        alt, image_id = match.group(1), match.group(2)
        try:
            image = CustomImage.objects.get(pk=image_id)
            url = image.get_rendition(DOC_IMAGE_RENDITION).url
            return f"![{alt}]({url})"
        except CustomImage.DoesNotExist:
            return f'*[image missing: id {image_id} — "{alt}"]*'

    return IMAGE_REF_RE.sub(_sub, md_text)


def _linkify_page_guide_hrefs(html: str) -> str:
    """
    Rewrites the relative .md links that assemble_page_guides.py already
    resolved (e.g. "tool.md", "../shared/seo.md") into real admin URLs.
    """
    def _sub(match):
        href = match.group(1)
        if href.startswith("../shared/") and href.endswith(".md"):
            slug = href[len("../shared/"):-len(".md")]
            url = reverse("documentation_shared_detail", args=[slug])
        elif href.endswith(".md") and not href.startswith("http"):
            slug = href[:-len(".md")]
            url = reverse("documentation_guide_detail", args=[slug])
        else:
            return match.group(0)
        return f'href="{url}"'

    return re.sub(r'href="([^"]+)"', _sub, html)


def _linkify_wagtail_refs(html: str, current_slug: str = None) -> str:
    """
    Item 1 content references other Item 1 units (and, in two places, the
    Page Guides section) as plain bold text, not Markdown links. Finds
    <strong>Exact Title</strong> spans matching another unit's H1 or a
    manual alias, and turns those into real links. Never links a unit to
    itself.
    """
    title_to_slug = _wagtail_title_to_slug()

    def _sub(match):
        name = match.group(1)
        if name in WAGTAIL_MANUAL_ALIASES:
            url = reverse(WAGTAIL_MANUAL_ALIASES[name])
            return f'<strong><a href="{url}">{name}</a></strong>'
        target_slug = title_to_slug.get(name)
        if target_slug and target_slug != current_slug:
            url = reverse("documentation_wagtail_detail", args=[target_slug])
            return f'<strong><a href="{url}">{name}</a></strong>'
        return match.group(0)

    return re.sub(r'<strong>([^<]+)</strong>', _sub, html)


def _render_page_guide(path: Path, resolve_images: bool = True) -> str:
    if not path.is_file():
        raise Http404(f"Guide file not found: {path.name}")
    text = path.read_text(encoding="utf-8")
    if resolve_images:
        text = _resolve_images(text)
    html = markdown.markdown(text, extensions=MD_EXTENSIONS)
    return _linkify_page_guide_hrefs(html)


def _render_wagtail_unit(path: Path, current_slug: str = None) -> str:
    if not path.is_file():
        raise Http404(f"Guide file not found: {path.name}")
    text = path.read_text(encoding="utf-8")
    html = markdown.markdown(text, extensions=MD_EXTENSIONS)
    return _linkify_wagtail_refs(html, current_slug=current_slug)


def guide_index_view(request):
    """The landing page: Item 1's "Getting started" unit, plus a card grid
    (Content / Governance / Advanced) as quick jump-off points."""
    html = _render_wagtail_unit(WAGTAIL_DIR / "getting-started.md", current_slug="getting-started")
    prev_item, next_item = _prev_next("wagtail", "getting-started")
    return render(request, "documentation/guide_page.html", {
        "page_title": "Fommes Administrator Guide",
        "breadcrumb_section": None,
        "content": mark_safe(html),
        "landing_cards": _build_landing_cards(),
        "nav_tree": _build_nav_tree(current_kind="wagtail", current_slug="getting-started"),
        "prev_item": prev_item,
        "next_item": next_item,
        "show_images_link": True,
    })


def wagtail_detail_view(request, slug):
    html = _render_wagtail_unit(WAGTAIL_DIR / f"{slug}.md", current_slug=slug)
    prev_item, next_item = _prev_next("wagtail", slug)
    tier = WAGTAIL_UNIT_TIER.get(slug, "content")
    return render(request, "documentation/guide_page.html", {
        "page_title": slug.replace("-", " ").title(),
        "breadcrumb_section": TIER_LABEL.get(tier),
        "content": mark_safe(html),
        "nav_tree": _build_nav_tree(current_kind="wagtail", current_slug=slug),
        "prev_item": prev_item,
        "next_item": next_item,
        "show_images_link": False,
    })


def guide_detail_view(request, slug):
    html = _render_page_guide(GUIDES_DIR / f"{slug}.md")
    prev_item, next_item = _prev_next("page", slug)
    tier = PAGE_TIER.get(slug, "content")
    return render(request, "documentation/guide_page.html", {
        "page_title": slug.replace("-", " ").title(),
        "breadcrumb_section": TIER_LABEL.get(tier),
        "content": mark_safe(html),
        "nav_tree": _build_nav_tree(current_kind="page", current_slug=slug),
        "prev_item": prev_item,
        "next_item": next_item,
        "show_images_link": False,
    })


def shared_detail_view(request, slug):
    html = _render_page_guide(GUIDES_DIR / "shared" / f"{slug}.md")
    return render(request, "documentation/guide_page.html", {
        "page_title": slug.replace("-", " ").title() + " (shared)",
        "breadcrumb_section": None,
        "content": mark_safe(html),
        "nav_tree": _build_nav_tree(),
        "prev_item": None,
        "next_item": None,
        "show_images_link": False,
    })


def doc_images_view(request):
    """Lists every image in the 'Documentation' collection with a
    ready-made Markdown snippet to copy — nobody looks up or types an
    image ID by hand."""
    from customimage.models import CustomImage
    from wagtail.models import Collection

    images = []
    try:
        collection = Collection.objects.get(name=DOC_IMAGES_COLLECTION_NAME)
        qs = CustomImage.objects.filter(collection=collection).order_by("-created_at")
        for image in qs:
            images.append({
                "id": image.id,
                "title": image.title,
                "thumb_url": image.get_rendition(DOC_IMAGE_THUMB_RENDITION).url,
                "snippet": f"![{image.title}](wagtail-image:{image.id})",
            })
        collection_missing = False
    except Collection.DoesNotExist:
        collection_missing = True

    return render(request, "documentation/doc_images.html", {
        "images": images,
        "collection_missing": collection_missing,
        "collection_name": DOC_IMAGES_COLLECTION_NAME,
        "nav_tree": _build_nav_tree(),
        "show_images_link": False,
    })
