# src/scripts/import_notes_to_drafts.py
"""
Standalone production script: import_notes_to_drafts.py
========================================================
Place at: src/scripts/import_notes_to_drafts.py

What it does
------------
1. Loads a SectionContentPage by slug from the Wagtail tree.
2. Extracts all `paragraph` blocks from its `body` (PillarBlock StreamField).
3. Strips HTML to plain text, then parses sections by `# slug` markers.
4. Finds matching child pages under a given parent page (matched by slug).
5. Writes the section text into each matching page's `draft` RichTextField,
   saved as a new Wagtail revision (not published).

Run (inside the python/django container on production)
------------------------------------------------------
    python scripts/import_notes_to_drafts.py \
        --notes-page-slug your-notes-page-slug \
        --parent-slug your-parent-slug

    # Always dry-run first:
    python scripts/import_notes_to_drafts.py \
        --notes-page-slug your-notes-page-slug \
        --parent-slug your-parent-slug \
        --dry-run

Options
-------
    --notes-page-slug   Slug of the SectionContentPage holding the notes. Required.
    --parent-slug       Slug of the parent whose children are the targets. Required.
    --dry-run           Parse and report matches without saving anything.
    --overwrite         Replace existing draft content. Default: append.
    --settings          Django settings module. Default: teki.settings.prod
"""

import argparse
import os
import re
import sys
import django


# ---------------------------------------------------------------------------
# Bootstrap Django
# ---------------------------------------------------------------------------

def bootstrap_django(settings_module: str) -> None:
    # Script lives at src/scripts/ — add src/ to path
    src_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if src_dir not in sys.path:
        sys.path.insert(0, src_dir)

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", settings_module)
    django.setup()


# ---------------------------------------------------------------------------
# HTML helpers
# ---------------------------------------------------------------------------

def strip_tags(html: str) -> str:
    """Remove all HTML tags, returning plain text."""
    return re.sub(r"<[^>]+>", "", html)


def decode_html_entities(text: str) -> str:
    """Decode common HTML entities to plain characters."""
    replacements = {
        "&amp;": "&",
        "&lt;": "<",
        "&gt;": ">",
        "&nbsp;": " ",
        "&#39;": "'",
        "&quot;": '"',
    }
    for entity, char in replacements.items():
        text = text.replace(entity, char)
    return text


def text_to_richtext_html(plain_text: str) -> str:
    """
    Convert plain text to minimal Wagtail-compatible RichText HTML.
    Blank lines -> paragraph breaks. Single newlines within a paragraph -> <br/>.
    """
    paragraphs = re.split(r"\n{2,}", plain_text.strip())
    parts = []
    for para in paragraphs:
        para = para.strip()
        if para:
            para_html = para.replace("\n", "<br/>")
            parts.append(f"<p>{para_html}</p>")
    return "".join(parts)


# ---------------------------------------------------------------------------
# Notes parser
# ---------------------------------------------------------------------------

def parse_notes(plain_text: str) -> dict:
    """
    Parse plain text into {slug: body_text} mapping.

    Rules
    -----
    - A section header is a line starting with a single `#` (not `##` etc.).
    - Slug = text after `#`, lowercased, spaces replaced with hyphens.
    - Consecutive `# slug` lines before a body are ALL assigned that same body.
    - Body runs until the next `#` header or EOF.
    - Same slug appearing in multiple separate blocks: bodies are appended.

    Example
    -------
        # formation
        # website
        Shared body text assigned to both slugs.

        # incentives
        Different body text.
    """
    lines = plain_text.splitlines()

    sections = []        # list of (list_of_slugs, body_text)
    current_slugs = []
    body_lines = []
    in_body = False

    for line in lines:
        stripped = line.strip()

        if re.match(r"^#(?!#)\s*\S", stripped):
            # This is a single-hash header line
            raw_slug = stripped.lstrip("#").strip()
            slug = raw_slug.lower().replace(" ", "-")

            if in_body and body_lines:
                sections.append((current_slugs[:], "\n".join(body_lines).strip()))
                current_slugs = []
                body_lines = []
                in_body = False

            current_slugs.append(slug)

        else:
            if current_slugs:
                in_body = True
                body_lines.append(line)

    # Flush the last section
    if current_slugs and body_lines:
        sections.append((current_slugs[:], "\n".join(body_lines).strip()))

    result = {}
    for slugs, body in sections:
        for slug in slugs:
            if slug in result:
                result[slug] = result[slug] + "\n\n" + body
            else:
                result[slug] = body

    return result


# ---------------------------------------------------------------------------
# Core logic
# ---------------------------------------------------------------------------

def run(notes_page_slug: str, parent_slug: str, dry_run: bool, overwrite: bool) -> None:
    from wagtail.models import Page
    from main.pages.section.section_content import SectionContentPage

    # ------------------------------------------------------------------ #
    # 1. Load the notes SectionContentPage
    # ------------------------------------------------------------------ #
    try:
        notes_page = SectionContentPage.objects.get(slug=notes_page_slug)
    except SectionContentPage.DoesNotExist:
        print(f"ERROR: No SectionContentPage found with slug '{notes_page_slug}'.")
        sys.exit(1)
    except SectionContentPage.MultipleObjectsReturned:
        print(f"ERROR: Multiple SectionContentPages found with slug '{notes_page_slug}'.")
        sys.exit(1)

    print(f"Notes page : '{notes_page.title}' (SectionContentPage, id={notes_page.id})")

    # ------------------------------------------------------------------ #
    # 2. Extract paragraph blocks -> plain text
    #    PillarBlock uses block_type='paragraph' for RichTextBlockWithFootnotes
    # ------------------------------------------------------------------ #
    if not hasattr(notes_page, "body"):
        print("ERROR: The notes page has no 'body' field.")
        sys.exit(1)

    raw_paragraphs = []
    for block in notes_page.body:
        if block.block_type == "paragraph":
            # str() on a RichText / RichTextWithFootnotes value gives expanded HTML
            html = str(block.value)
            plain = decode_html_entities(strip_tags(html))
            raw_paragraphs.append(plain)

    if not raw_paragraphs:
        print("WARNING: No 'paragraph' blocks found in the notes page body.")
        print("         Check that the notes page has content and uses paragraph blocks.")
        sys.exit(0)

    full_plain_text = "\n".join(raw_paragraphs)

    # ------------------------------------------------------------------ #
    # 3. Parse {slug: body_text}
    # ------------------------------------------------------------------ #
    notes_map = parse_notes(full_plain_text)

    if not notes_map:
        print("WARNING: No `# slug` sections found in the extracted text.")
        print("         Make sure your notes use lines starting with `# slug-name`.")
        sys.exit(0)

    print(f"Parsed {len(notes_map)} slug(s): {', '.join(sorted(notes_map.keys()))}")

    # ------------------------------------------------------------------ #
    # 4. Resolve parent page
    # ------------------------------------------------------------------ #
    try:
        parent_page = Page.objects.get(slug=parent_slug)
    except Page.DoesNotExist:
        print(f"ERROR: Parent page with slug '{parent_slug}' not found.")
        sys.exit(1)
    except Page.MultipleObjectsReturned:
        print(f"ERROR: Multiple pages share slug '{parent_slug}'. Slug must be unique.")
        sys.exit(1)

    print(f"Parent page: '{parent_page.title}' (id={parent_page.id})")

    # ------------------------------------------------------------------ #
    # 5. Fetch matching child pages under parent
    # ------------------------------------------------------------------ #
    children = (
        parent_page.get_children()
        .filter(slug__in=list(notes_map.keys()))
        .specific()
    )

    matched_slugs = {page.slug for page in children}
    unmatched = set(notes_map.keys()) - matched_slugs

    if unmatched:
        print(f"WARNING: No child page found for slug(s): {', '.join(sorted(unmatched))}")

    if not children:
        print("WARNING: No matching child pages found. Exiting.")
        sys.exit(0)

    # ------------------------------------------------------------------ #
    # 6. Write draft field on each matched page
    # ------------------------------------------------------------------ #
    saved = 0
    skipped = 0

    for page in children:
        if not hasattr(page, "draft"):
            print(f"  SKIP  '{page.slug}' — {type(page).__name__} has no 'draft' field.")
            skipped += 1
            continue

        body_html = text_to_richtext_html(notes_map[page.slug])
        existing = getattr(page, "draft", "") or ""

        if dry_run:
            action = "overwrite" if (overwrite or not existing) else "append"
            print(
                f"  DRY   '{page.slug}' ({type(page).__name__}): "
                f"would {action} draft "
                f"[existing {len(existing)} chars -> incoming {len(body_html)} chars]"
            )
            continue

        page.draft = body_html if (overwrite or not existing) else existing + "\n" + body_html

        revision = page.save_revision()
        revision.save()
        print(f"  SAVED '{page.slug}' ({type(page).__name__}) — revision id={revision.id}")
        saved += 1

    # ------------------------------------------------------------------ #
    # 7. Summary
    # ------------------------------------------------------------------ #
    if dry_run:
        print("\nDry-run complete — nothing was saved.")
    else:
        print(f"\nDone. Saved: {saved}  Skipped: {skipped}  Unmatched slugs: {len(unmatched)}")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=(
            "Parse a SectionContentPage notes body by #slug markers "
            "and write each section into the matching page's draft field."
        )
    )
    parser.add_argument(
        "--notes-page-slug",
        required=True,
        help="Slug of the SectionContentPage that holds the notes.",
    )
    parser.add_argument(
        "--parent-slug",
        required=True,
        help="Slug of the parent page whose children are the targets.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        default=False,
        help="Report what would happen without saving anything.",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        default=False,
        help="Overwrite existing draft content. Default: append.",
    )
    parser.add_argument(
        "--settings",
        default="teki.settings.prod",
        help="Django settings module. Default: teki.settings.prod",
    )

    args = parser.parse_args()
    bootstrap_django(args.settings)
    run(
        notes_page_slug=args.notes_page_slug,
        parent_slug=args.parent_slug,
        dry_run=args.dry_run,
        overwrite=args.overwrite,
    )