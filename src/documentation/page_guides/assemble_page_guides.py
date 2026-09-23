#!/usr/bin/env python3
"""
Item 3 assembly step — link resolution + index generation.

Does NOT touch source files in page_guides/. Reads them, resolves the
informal "**Name**" / "**Name** (shared)" cross-references into real
relative Markdown links, and writes the result to page_guides/assembled/,
alongside a generated index.md grouped by Page Catalog category.

This is deliberately render-target-agnostic: the output is plain Markdown
with real relative links, which works as-is on GitHub, through a static
site generator, or as input to a further Wagtail-embedded renderer. It
makes no assumption about which of those you pick.

Usage (from repo root):
    python src/documentation/page_guides/assemble_page_guides.py

Safe to re-run — it only reads page_guides/*.md and shared/*.md, and only
writes under page_guides/assembled/.
"""
import re
import shutil
from pathlib import Path

# ---------------------------------------------------------------------------
# Config — adjust PAGE_GUIDES_DIR if this script moves relative to the files.
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
PAGE_GUIDES_DIR = SCRIPT_DIR
SHARED_DIR = PAGE_GUIDES_DIR / "shared"
OUTPUT_DIR = PAGE_GUIDES_DIR / "assembled"

# Title -> filename (stem, no .md) for every page guide.
# Hardcoded because a few filenames don't match their H1 exactly
# (e.g. "Governmental Unit" -> govunit.md, "Fictionary Item" -> fictionary.md).
PAGE_TITLE_TO_FILE = {
    "Section Landing": "section-landing",
    "Author": "author",
    "Project": "project",
    "Tool": "tool",
    "Article": "article",
    "Fictionary Index": "fictionary-index",
    "Fictionary Item": "fictionary",
    "Governmental Unit": "govunit",
    "Section Content": "section-content",
    "Mandate": "mandate",
    "Domain": "domain",
    "Specification": "specification",
    "Initiative": "initiative",
    "Topic": "topic",
    "Decision": "decision",
    "FendApp": "fendapp",
    "Authors": "authors",
    "Governance Unit Index": "govunit-index",
    "Policy Index": "policy-index",
    "Specification Index": "specification-index",
    "Section Index": "section-index",
    "Policy": "policy",
}

# Page Catalog category for each file stem — used only to group the index.
# Source: catalog.yaml `category:` key, as pasted into this conversation.
CATEGORY = {
    "section-landing": "editorial", "author": "editorial", "article": "editorial",
    "section-content": "editorial",
    "topic": "knowledge",
    "project": "activity", "tool": "activity",
    "fendapp": "application", "fictionary-index": "application", "fictionary": "application",
    "authors": "structure",
    "govunit-index": "governance", "govunit": "governance", "domain": "governance",
    "policy-index": "governance", "policy": "governance", "decision": "governance",
    "mandate": "governance", "specification-index": "governance",
    "specification": "governance", "initiative": "governance",
    "section-index": "editorial",
}
# Aliases for page cross-references that use catalog.yaml's shorter `name:` value
# instead of the guide's disambiguated H1 (e.g. catalog.yaml calls it "Fictionary",
# the guide is titled "Fictionary Item" to distinguish it from "Fictionary Index").
PAGE_ALIASES = {
    "Fictionary": "fictionary",
}
PAGE_TITLE_TO_FILE.update(PAGE_ALIASES)

CATEGORY_ORDER = ["editorial", "knowledge", "activity", "application", "structure", "governance"]
CATEGORY_LABEL = {
    "editorial": "Editorial & structural pages",
    "knowledge": "Knowledge",
    "activity": "Activity",
    "application": "Application",
    "structure": "Structure",
    "governance": "Governance",
}

# Shared-concept H1 title -> filename (stem, no .md), under shared/.
SHARED_TITLE_TO_FILE = {}  # populated by scanning shared/*.md at runtime

# Manual aliases for shared concepts whose H1 is disambiguated (e.g. "Draft (field)")
# but which every guide references by its short name (e.g. "**Draft**"). Add here,
# not by renaming the H1s, since the disambiguation in the H1 itself is intentional.
SHARED_ALIASES = {
    "Draft": "draft",
    "Categories": "categories",
    "Footnotes": "footnotes",
}


def read_h1(path: Path) -> str:
    """First '# ' line in the file, stripped."""
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def build_shared_lookup():
    if not SHARED_DIR.is_dir():
        print(f"WARNING: {SHARED_DIR} not found — no shared-concept links will resolve.")
        return
    for md in sorted(SHARED_DIR.glob("*.md")):
        title = read_h1(md)
        SHARED_TITLE_TO_FILE[title] = md.stem
        # Deliberately NOT auto-aliasing by stripping "(...)" or "— ..." suffixes —
        # several "Body — ..." files share the word "Body", so a generic short-name
        # alias would be ambiguous there. Only the explicit, hand-checked
        # SHARED_ALIASES above are safe to add automatically.
    for short_name, stem in SHARED_ALIASES.items():
        if short_name not in SHARED_TITLE_TO_FILE:
            SHARED_TITLE_TO_FILE[short_name] = stem


def resolve_shared_refs(text: str, current_file_rel_depth: int) -> str:
    """
    Replace: **<Concept Title>** (shared)
    with:    [**<Concept Title>**](../shared/<file>.md) (shared)
    Only replaces when the bolded text exactly matches a known shared
    file's H1 title — never a partial/field-name match.
    """
    def _sub(m):
        name = m.group(1)
        if name in SHARED_TITLE_TO_FILE:
            target = f"../shared/{SHARED_TITLE_TO_FILE[name]}.md"
            return f"[**{name}**]({target}) (shared)"
        return m.group(0)  # leave untouched — not a known shared concept

    return re.sub(r"\*\*([^*\n]+)\*\*\s\(shared\)", _sub, text)


def resolve_page_refs(text: str, current_stem: str) -> str:
    """
    Replace bold page-name mentions (e.g. "Use **Tool** instead") with a
    link to that page's guide, EXCEPT:
      - self-references (a page doesn't link to itself)
      - names not in PAGE_TITLE_TO_FILE (left untouched, e.g. field names)
    """
    def _sub(m):
        name = m.group(1)
        target_stem = PAGE_TITLE_TO_FILE.get(name)
        if target_stem and target_stem != current_stem:
            return f"[**{name}**]({target_stem}.md)"
        return m.group(0)

    # Only match bold spans NOT immediately followed by " (shared)" —
    # those were already handled by resolve_shared_refs.
    return re.sub(r"\*\*([^*\n]+)\*\*(?!\s\(shared\))", _sub, text)


def assemble():
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir(parents=True)
    (OUTPUT_DIR / "shared").mkdir()

    build_shared_lookup()
    if not SHARED_TITLE_TO_FILE:
        print("No shared files found — aborting so nothing is silently half-linked.")
        return

    # Copy shared files through unchanged (they don't currently cross-link
    # each other, and if they start to, this script would need a second
    # pass — not needed yet).
    for md in SHARED_DIR.glob("*.md"):
        shutil.copy(md, OUTPUT_DIR / "shared" / md.name)

    page_files = sorted(
        p for p in PAGE_GUIDES_DIR.glob("*.md")
        if p.parent == PAGE_GUIDES_DIR  # top-level only, not shared/ or assembled/
    )

    unmapped = []
    written = []
    for md in page_files:
        stem = md.stem
        if stem not in CATEGORY:
            unmapped.append(stem)
        text = md.read_text(encoding="utf-8")
        text = resolve_shared_refs(text, current_file_rel_depth=0)
        text = resolve_page_refs(text, current_stem=stem)
        out_path = OUTPUT_DIR / md.name
        out_path.write_text(text, encoding="utf-8")
        written.append((stem, read_h1(md)))

    # Build category-grouped index
    by_category = {c: [] for c in CATEGORY_ORDER}
    for stem, title in written:
        cat = CATEGORY.get(stem, "governance")
        by_category.setdefault(cat, []).append((title, stem))

    lines = ["# Fommes Administrator Guide — Page Guides", ""]
    for cat in CATEGORY_ORDER:
        entries = sorted(by_category.get(cat, []))
        if not entries:
            continue
        lines.append(f"## {CATEGORY_LABEL[cat]}")
        lines.append("")
        for title, stem in entries:
            lines.append(f"- [{title}]({stem}.md)")
        lines.append("")
    (OUTPUT_DIR / "index.md").write_text("\n".join(lines), encoding="utf-8")

    print(f"Wrote {len(written)} page guides + index.md to {OUTPUT_DIR}")
    if unmapped:
        print(f"WARNING: no category found for: {', '.join(unmapped)} — check CATEGORY dict.")


if __name__ == "__main__":
    assemble()
