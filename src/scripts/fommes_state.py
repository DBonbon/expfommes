#!/usr/bin/env python3
"""
fommes_state.py — generate fommes-state.md from decisions.md.

Usage:
    python fommes_state.py [--decisions PATH] [--project-dir PATH] [--out PATH] [--no-scan]

Defaults assume it's run from the repo root, with decisions.md at the root
and source files under src/ (adjust DEFAULT_* below to match your layout,
or pass flags).
"""
import argparse
import hashlib
import re
import os
from datetime import datetime
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_DECISIONS = str(SCRIPT_DIR.parent / "meta" / "decisions.md")   # src/meta/decisions.md
DEFAULT_PROJECT_DIR = str(SCRIPT_DIR.parent)                            # src/  (scanned for drift)
DEFAULT_OUT = str(SCRIPT_DIR.parent / "meta" / "fommes-state.md")       # src/meta/fommes-state.md

# status marker -> bucket
DONE_MARK = "✅"
PENDING_MARK = ("⏳", "🔄")
EXPLORING_MARK = "🔍"

STOPWORDS = {"True", "False", "None", "self", "django", "models", "admin", "status",
             "id", "name", "url", "title", "date", "field", "fields", "index", "model"}


def parse_index_table(text):
    """Pull (id, area, title, status) rows from the '## Index' markdown table."""
    rows = []
    in_table = False
    for line in text.splitlines():
        if line.strip().startswith("| ID "):
            in_table = True
            continue
        if in_table:
            if not line.strip().startswith("|"):
                break
            if line.strip().startswith("|----"):
                continue
            parts = [p.strip() for p in line.strip().strip("|").split("|")]
            if len(parts) >= 4 and re.match(r"D-\d{3}", parts[0]):
                rows.append((parts[0], parts[1], parts[2], parts[3]))
    return rows


def bucket(status):
    if status.startswith(DONE_MARK):
        return "done"
    if status.startswith(PENDING_MARK):
        return "pending"
    if status.startswith(EXPLORING_MARK):
        return "exploring"
    return "triage"  # status text present but not in the recognized marker set


def split_blocks(text):
    """Return {id: full body text} for every '### D-XXX' section."""
    blocks = re.split(r"\n(?=### D-\d{3})", text)
    out = {}
    for b in blocks:
        m = re.match(r"### (D-\d{3})", b)
        if m:
            out[m.group(1)] = b
    return out


def build_haystack(project_dir, exclude_paths):
    exclude_abs = {os.path.abspath(p) for p in exclude_paths}
    text_chunks = []
    for root, _, files in os.walk(project_dir):
        if any(skip in root for skip in ("/.git", "/node_modules", "/__pycache__", "/.venv")):
            continue
        for fn in files:
            if fn.endswith(".py"):  # .py only: .txt/.md can be stale dumps/inventories, not live source
                fp = os.path.join(root, fn)
                if os.path.abspath(fp) in exclude_abs:
                    continue  # never let decisions.md (or the generated state file) confirm itself
                try:
                    with open(fp, encoding="utf-8", errors="ignore") as fh:
                        text_chunks.append(fh.read())
                except OSError:
                    pass
    return "\n".join(text_chunks)


def drift_candidates(block):
    toks = set()
    for s in re.findall(r"`([^`]+)`", block):
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*(\.py)?$", s) and len(s) > 4:
            toks.add(s)
    return toks


def scan_drift(blocks, haystack):
    """Heuristic only: bare identifiers named in a decision that don't
    appear anywhere in the current source. Expect noise — decisions that
    describe something being renamed/removed will always show up here.
    Read results, don't trust them blindly."""
    flags = {}
    for did, block in blocks.items():
        misses = []
        for t in sorted(drift_candidates(block)):
            if t in STOPWORDS:
                continue
            if not re.search(r"\b" + re.escape(t) + r"\b", haystack):
                misses.append(t)
        if misses:
            flags[did] = misses
    return flags


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--decisions", default=DEFAULT_DECISIONS)
    ap.add_argument("--project-dir", default=DEFAULT_PROJECT_DIR)
    ap.add_argument("--out", default=DEFAULT_OUT)
    ap.add_argument("--no-scan", action="store_true", help="skip the drift heuristic (faster)")
    args = ap.parse_args()

    with open(args.decisions, encoding="utf-8") as f:
        text = f.read()

    rows = parse_index_table(text)
    blocks = split_blocks(text)

    buckets = {"done": [], "pending": [], "exploring": [], "triage": []}
    for did, area, title, status in rows:
        buckets[bucket(status)].append((did, area, title, status))

    def grouped(items):
        """Group (id, area, title, status) tuples by area, areas sorted, items within area by id."""
        by_area = {}
        for did, area, title, status in items:
            by_area.setdefault(area, []).append((did, title, status))
        out_lines = []
        for area in sorted(by_area):
            out_lines.append(f"**{area}**")
            for did, title, status in sorted(by_area[area]):
                out_lines.append(f"- {did} — {title} _( {status[:70]} )_")
            out_lines.append("")
        return out_lines

    lines = []
    lines.append("# Fommes — Project State")
    mtime = datetime.fromtimestamp(os.path.getmtime(args.decisions))
    lines.append(f"_Generated {datetime.now():%Y-%m-%d %H:%M:%S}_")
    lines.append(f"_Source file: `{args.decisions}`, last modified {mtime:%Y-%m-%d %H:%M:%S}, {len(rows)} decisions_")
    goals_path = Path(args.decisions).resolve().parent / "state" / "goals.md"
    if goals_path.exists():
        lines.append(f"_Measured against: `{goals_path}`_")
    lines.append("")
    lines.append("## Summary")
    lines.append(f"- ✅ Done / Active: {len(buckets['done'])}")
    lines.append(f"- ⏳ Pending: {len(buckets['pending'])}")
    lines.append(f"- 🔍 Exploring: {len(buckets['exploring'])}")
    lines.append(f"- ❓ Needs triage (status not in ✅/⏳/🔄/🔍 form): {len(buckets['triage'])}")
    lines.append("")

    lines.append("## Open — Pending Implementation")
    lines.append("_Grouped by area — this is your priority list._")
    lines.append("")
    lines += grouped(buckets["pending"]) if buckets["pending"] else ["_None._", ""]

    lines.append("## Open — Exploring / Not Yet Built")
    lines += grouped(buckets["exploring"]) if buckets["exploring"] else ["_None._", ""]

    lines.append("## Needs Triage")
    lines.append("Status text exists but isn't in the normalized ✅/⏳/🔄/🔍 form — "
                  "can't tell at a glance if these are open or closed. Worth a manual pass.")
    if buckets["triage"]:
        for did, area, title, status in buckets["triage"]:
            lines.append(f"- **{did}** ({area}) — {title} _( {status[:80]} )_")
    else:
        lines.append("_None._")
    lines.append("")

    lines.append("## Done / Active — by area")
    lines.append("<details><summary>%d decisions</summary>\n" % len(buckets["done"]))
    lines += grouped(buckets["done"])
    lines.append("</details>")
    lines.append("")

    if not args.no_scan:
        haystack = build_haystack(args.project_dir, exclude_paths=[args.decisions, args.out])
        flags = scan_drift(blocks, haystack)
        lines.append("## Drift Flags (heuristic — verify manually, expect noise)")
        lines.append(
            "A decision is flagged if it names something (in backticks) that doesn't "
            "literally appear anywhere under `%s`. Decisions describing a rename/removal "
            "will always flag their *old* names — that's expected, not a bug. Read before acting."
            % args.project_dir
        )
        if flags:
            for did in sorted(flags):
                lines.append(f"- **{did}**: {', '.join(flags[did])}")
        else:
            lines.append("_None — or `--project-dir` didn't find your source files (check the path)._")
        lines.append("")

    with open(args.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Wrote {args.out}: {len(buckets['done'])} done, {len(buckets['pending'])} pending, "
          f"{len(buckets['exploring'])} exploring, {len(buckets['triage'])} triage.")


if __name__ == "__main__":
    main()