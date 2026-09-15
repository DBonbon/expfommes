# src/scripts/attach_footnotes.py
"""
scripts/attach_footnotes.py

General-purpose tool. Takes a single markdown file containing the full
article text (with inline [^n] markers) plus a "## References" section
([^n]: citation text), and:

  1. Creates a Footnote row per reference.
  2. Converts the markdown body to Draftail-compatible HTML, inserting
     <footnote id="..."> tags exactly at each [^n] position during
     conversion (no post-hoc guessing required).
  3. Writes the result as the page's entire `body` StreamField
     (a single 'paragraph' block) and saves a revision.

Does NOT publish. Review in admin, then:
    page.get_latest_revision().publish()

Deployment location (confirmed, D-035):
    ~/project/src/src/scripts/attach_footnotes.py
    SSH via `ssh render` lands at ~/project/src -- one `cd src` reaches
    the app directory (where manage.py and this script's parent live).

Usage (local, docker-compose):
    docker-compose exec -T python python manage.py shell < src/scripts/attach_footnotes.py

Usage (production):
    # 1. copy the .md to the server (from local PowerShell)
    scp "C:\\path\\to\\article.md" render:/tmp/

    # 2. SSH in, one cd, then run -- PAGE_ID/MD_PATH passed via env vars,
    #    no file edit or commit needed per run
    ssh render
    cd src
    FOOTNOTE_PAGE_ID=470 FOOTNOTE_MD_PATH=/tmp/article.md python manage.py shell < scripts/attach_footnotes.py

    # 3. clean up
    rm /tmp/article.md

NOTE: first run against a scratch/duplicate page to confirm the
`page.body = [...]` assignment behaves as expected in your Wagtail
version before trusting it on real content -- this write path has not
been exercised in this project yet, unlike the rest of this script.
"""

import os
import re
from uuid import uuid4

from wagtail.models import Page
from wagtail_footnotes.models import Footnote

# ---- CONFIGURE PER RUN --------------------------------------------------
# Override via environment variables (works with `manage.py shell < file`,
# which has no argv access) -- falls back to these defaults if unset.
PAGE_ID = int(os.environ.get("FOOTNOTE_PAGE_ID", 465))
MD_PATH = os.environ.get("FOOTNOTE_MD_PATH", "scripts/tmp/article-a-why-organizations-need-one-goal.md")
# --------------------------------------------------------------------------

FOOTNOTE_INLINE_RE = re.compile(r'\[\^(\d+)\]')
REFERENCE_LINE_RE = re.compile(r'^\[\^(\d+)\]:\s*(.+)$', re.MULTILINE)
ITALIC_MD_RE = re.compile(r'\*([^*]+)\*')
REFERENCES_HEADER_RE = re.compile(r'^#+\s*References\s*$', re.MULTILINE | re.IGNORECASE)


def split_body_and_refs(content: str):
    ref_header_match = REFERENCES_HEADER_RE.search(content)
    first_ref_line = REFERENCE_LINE_RE.search(content)
    if ref_header_match:
        split_at = ref_header_match.start()
    elif first_ref_line:
        split_at = first_ref_line.start()
    else:
        split_at = len(content)

    body_raw = content[:split_at].strip()
    body_raw = re.sub(r'\n?-{3,}\s*$', '', body_raw).strip()

    refs = {int(m.group(1)): m.group(2).strip() for m in REFERENCE_LINE_RE.finditer(content)}
    return body_raw, refs


def convert_inline(text: str, footnote_uuids: dict) -> str:
    text = ITALIC_MD_RE.sub(r'<i>\1</i>', text)

    def repl(match):
        n = int(match.group(1))
        uid = footnote_uuids.get(n)
        if not uid:
            return match.group(0)  # leave literal [^n] if no matching reference -- flagged separately
        return f'<footnote id="{uid}">{n}</footnote>'

    return FOOTNOTE_INLINE_RE.sub(repl, text)


def convert_body(body_raw: str, footnote_uuids: dict) -> str:
    blocks = []
    for para in re.split(r'\n\s*\n', body_raw):
        para = para.strip()
        if not para:
            continue
        if para.startswith('## '):
            blocks.append(f'<h2>{convert_inline(para[3:].strip(), footnote_uuids)}</h2>')
        elif para.startswith('# '):
            blocks.append(f'<h1>{convert_inline(para[2:].strip(), footnote_uuids)}</h1>')
        else:
            blocks.append(f'<p>{convert_inline(para, footnote_uuids)}</p>')
    return ''.join(blocks)


def main():
    page = Page.objects.get(id=PAGE_ID).specific
    print(f"Page {PAGE_ID}: {type(page).__name__} | live={page.live} | has_unpublished_changes={page.has_unpublished_changes}")

    with open(MD_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    body_raw, refs = split_body_and_refs(content)
    if not refs:
        print(f"No '[^n]: ...' reference lines found in {MD_PATH}. Aborting.")
        return
    print(f"Found {len(refs)} references: {sorted(refs.keys())}")

    inline_refs = {int(n) for n in FOOTNOTE_INLINE_RE.findall(body_raw)}
    missing_defs = inline_refs - set(refs.keys())
    unused_defs = set(refs.keys()) - inline_refs
    if missing_defs:
        print(f"WARNING: inline markers with no reference definition: {sorted(missing_defs)} -- left as literal [^n].")
    if unused_defs:
        print(f"WARNING: reference definitions never referenced in body: {sorted(unused_defs)} -- footnotes created but orphaned.")

    footnote_uuids = {}
    for n, text in refs.items():
        fn_uuid = uuid4()
        italicized = ITALIC_MD_RE.sub(r'<i>\1</i>', text)
        Footnote.objects.create(
            page=page,
            uuid=fn_uuid,
            text=f"<p>{italicized}</p>",
            locale=page.locale,
        )
        footnote_uuids[n] = str(fn_uuid)
        print(f"[{n}] footnote created -> {fn_uuid}")

    html = convert_body(body_raw, footnote_uuids)

    page.body = [{"type": "paragraph", "value": html, "id": str(uuid4())}]
    revision = page.save_revision()
    print(f"Body written ({len(html)} chars), 1 block.")
    print(f"Saved revision id: {revision.id} | live: {page.live} | has_unpublished_changes: {page.has_unpublished_changes}")
    print("NOT published. Review in admin, then: page.get_latest_revision().publish()")


main()