"""
src/documentation/admin_views.py

Read-only admin views for the Fommes Administrator Guide. Content sources:
  - page_guides/assembled/  page guides and shared texts (render_page_guides)
  - wagtail/adapted/        Wagtail basics, adapted for Fommes
  - getting_started/        Getting started stories
  - static/documentation/screens/  screenshots, referenced as ![alt](shot:<id>)

The guide's structure — sections, their introductions, groups and entries —
comes from navigation.yaml (see documentation/navigation.py). Sidebar,
breadcrumbs, previous/next links and landing cards are all derived from it.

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
from django.http import Http404
from django.shortcuts import render
from django.templatetags.static import static
from django.urls import reverse
from django.utils.html import escape
from django.utils.safestring import mark_safe

from documentation import navigation
from documentation.screens import spec as screens

GUIDES_DIR = navigation.GUIDES_DIR
WAGTAIL_DIR = navigation.WAGTAIL_DIR

IMAGE_REF_RE = re.compile(r'!\[([^\]]*)\]\(wagtail-image:(\d+)\)')
MD_EXTENSIONS = ["tables", "fenced_code"]

DOC_IMAGES_COLLECTION_NAME = "Documentation"
DOC_IMAGE_RENDITION = "width-1000"
DOC_IMAGE_THUMB_RENDITION = "max-165x165"

LANDING_SLUG = "getting-started"   # Wagtail-basics unit shown on the guide's home page

# Item 1's prose mentions "Page Type Guide" as a forward reference to the
# "What to create" section.
WAGTAIL_MANUAL_ALIASES = {
    "Page Type Guide": ("documentation_section", ["what-to-create"]),
}


# ---------------------------------------------------------------------------
# Navigation (navigation.yaml)
# ---------------------------------------------------------------------------
def _entry_url(kind: str, slug: str):
    if kind == "wagtail":
        if slug == LANDING_SLUG:
            return reverse("documentation_guide_index")
        return reverse("documentation_wagtail_detail", args=[slug])
    if kind == "page":
        return reverse("documentation_guide_detail", args=[slug])
    if kind == "shared":
        return reverse("documentation_shared_detail", args=[slug])
    if kind == "story":
        return reverse("documentation_story_detail", args=[slug])
    return None                                            # planned: not linked


def _build_nav_tree(current_kind: str = None, current_slug: str = None, current_section: str = None):
    """Sections from navigation.yaml with URLs and the active entry marked."""
    tree = navigation.resolve(navigation.load())
    for section in tree:
        section["url"] = reverse("documentation_section", args=[section["key"]])
        section["is_current"] = section["key"] == current_section
        for group in section["groups"]:
            for entry in group["entries"]:
                entry["url"] = _entry_url(entry["kind"], entry["slug"])
                entry["active"] = entry["kind"] == current_kind and entry["slug"] == current_slug
            group["has_active"] = any(e["active"] for e in group["entries"])
        section["has_active"] = section["is_current"] or any(g["has_active"] for g in section["groups"])
    return tree


def _flatten(nav_tree):
    return [e for s in nav_tree for g in s["groups"] for e in g["entries"] if e["url"]]


def _find(nav_tree, kind: str, slug: str):
    """(section, entry) of the first navigation entry for kind/slug, or (None, None)."""
    for section in nav_tree:
        for group in section["groups"]:
            for entry in group["entries"]:
                if entry["kind"] == kind and entry["slug"] == slug:
                    return section, entry
    return None, None


def _prev_next(nav_tree, current_kind: str, current_slug: str):
    """Previous/next across the whole guide, in navigation order."""
    flat = _flatten(nav_tree)
    for i, item in enumerate(flat):
        if item["kind"] == current_kind and item["slug"] == current_slug:
            prev_item = flat[i - 1] if i > 0 else None
            next_item = flat[i + 1] if i < len(flat) - 1 else None
            return ({"title": prev_item["title"], "url": prev_item["url"]} if prev_item else None,
                    {"title": next_item["title"], "url": next_item["url"]} if next_item else None)
    return None, None


def _landing_cards(nav_tree):
    """One card per section, linking to the section's introduction."""
    cards = []
    for section in nav_tree:
        count = sum(1 for g in section["groups"] for e in g["entries"] if e["url"])
        cards.append({"title": section["title"], "url": section["url"],
                      "description": " ".join(section["intro"].split()), "count": count})
    return cards


def _wagtail_title_to_slug():
    return {navigation.read_h1(p): p.stem for p in WAGTAIL_DIR.glob("*.md")}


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


def _resolve_shots(md_text: str) -> str:
    """
    Replace ![alt](shot:<id>) with the committed screenshot
    static/documentation/screens/<id>.png (screens/shots.yaml). A missing
    picture shows a visible marker; build_admin_guide --check reports it too.
    """
    def _sub(match):
        alt, shot_id = match.group(1), match.group(2)
        if screens.png_path(shot_id).exists():
            try:
                return f"![{alt}]({static(screens.STATIC_PREFIX + shot_id + '.png')})"
            except ValueError:                      # not collected yet (manifest storage)
                pass
        return f'*[picture missing: {shot_id} — "{alt}"]*'

    return screens.SHOT_REF_RE.sub(_sub, md_text)


def _linkify_page_guide_hrefs(html: str) -> str:
    """
    Rewrites the relative .md links written by render_page_guides
    (e.g. "tool.md", "../shared/seo.md") into real admin URLs.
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
            route, args = WAGTAIL_MANUAL_ALIASES[name]
            url = reverse(route, args=args)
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
    text = _resolve_shots(path.read_text(encoding="utf-8"))
    if resolve_images:
        text = _resolve_images(text)
    html = markdown.markdown(text, extensions=MD_EXTENSIONS)
    return _linkify_page_guide_hrefs(html)


def _render_wagtail_unit(path: Path, current_slug: str = None) -> str:
    if not path.is_file():
        raise Http404(f"Guide file not found: {path.name}")
    text = _resolve_shots(path.read_text(encoding="utf-8"))
    html = markdown.markdown(text, extensions=MD_EXTENSIONS)
    return _linkify_wagtail_refs(html, current_slug=current_slug)


def _page(request, nav_tree, html, title, section=None, kind=None, slug=None, **extra):
    prev_item, next_item = _prev_next(nav_tree, kind, slug) if kind else (None, None)
    context = {
        "page_title": title,
        "breadcrumb_section": section["title"] if section else None,
        "breadcrumb_url": section["url"] if section else None,
        "content": mark_safe(html),
        "nav_tree": nav_tree,
        "prev_item": prev_item,
        "next_item": next_item,
        "show_images_link": False,
    }
    context.update(extra)
    return render(request, "documentation/guide_page.html", context)


def guide_index_view(request):
    """The guide's home page: the Getting started unit, plus one card per section."""
    nav_tree = _build_nav_tree("wagtail", LANDING_SLUG)
    html = _render_wagtail_unit(WAGTAIL_DIR / f"{LANDING_SLUG}.md", current_slug=LANDING_SLUG)
    return _page(request, nav_tree, html, "Fommes Administrator Guide", kind="wagtail", slug=LANDING_SLUG,
                 landing_cards=_landing_cards(nav_tree), show_images_link=True)


def section_view(request, key):
    """A section's own page: its introduction and the list of what it contains."""
    nav_tree = _build_nav_tree(current_section=key)
    section = next((s for s in nav_tree if s["key"] == key), None)
    if section is None:
        raise Http404(f"Unknown guide section: {key}")
    parts = [f"<h1>{escape(section['title'])}</h1>",
             markdown.markdown(_resolve_shots(section["intro"]), extensions=MD_EXTENSIONS)]
    for group in section["groups"]:
        if group["title"]:
            parts.append(f"<h2>{escape(group['title'])}</h2>")
        items = []
        for entry in group["entries"]:
            title = escape(entry["title"])
            items.append(f'<li><a href="{entry["url"]}">{title}</a></li>' if entry["url"]
                         else f"<li>{title} <em>(in preparation)</em></li>")
        parts.append("<ul>" + "".join(items) + "</ul>")
    return _page(request, nav_tree, "\n".join(parts), section["title"])


def wagtail_detail_view(request, slug):
    path = WAGTAIL_DIR / f"{slug}.md"
    html = _render_wagtail_unit(path, current_slug=slug)
    nav_tree = _build_nav_tree("wagtail", slug)
    section, _ = _find(nav_tree, "wagtail", slug)
    return _page(request, nav_tree, html, navigation.read_h1(path), section, "wagtail", slug)


def guide_detail_view(request, slug):
    html = _render_page_guide(GUIDES_DIR / f"{slug}.md")
    nav_tree = _build_nav_tree("page", slug)
    section, entry = _find(nav_tree, "page", slug)
    title = entry["title"] if entry else slug.replace("-", " ").title()
    return _page(request, nav_tree, html, title, section, "page", slug)


def shared_detail_view(request, slug):
    html = _render_page_guide(GUIDES_DIR / "shared" / f"{slug}.md")
    nav_tree = _build_nav_tree("shared", slug)
    section, entry = _find(nav_tree, "shared", slug)
    title = entry["title"] if entry else slug.replace("-", " ").title()
    return _page(request, nav_tree, html, title, section, "shared", slug)


def story_detail_view(request, slug):
    """A Getting started story (getting_started/<slug>.md): steps with screenshots."""
    path = navigation.STORIES_DIR / f"{slug}.md"
    html = _render_page_guide(path, resolve_images=False)
    nav_tree = _build_nav_tree("story", slug)
    section, _ = _find(nav_tree, "story", slug)
    return _page(request, nav_tree, html, navigation.read_h1(path), section, "story", slug)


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
