# src/documentation/page_catalog/decisions.py
"""Locate design context in decisions.md. Evidence only; never copied into the catalog."""
import re

HEADING = re.compile(r"^###\s+(D-\d+)\s*[—–-]+\s*(.+?)\s*$", re.MULTILINE)


def parse_decisions(text):
    """[(id, title, body)] from `### D-NNN — Title` headings (the index table is not used)."""
    matches = list(HEADING.finditer(text))
    records = []
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        records.append((m.group(1), m.group(2), text[m.end():end]))
    return records


def find_context(records, class_names, limit=3):
    """Decisions naming any of the classes; title hits rank above body hits, newer first."""
    patterns = [re.compile(r"\b" + re.escape(n) + r"\b") for n in class_names if n]
    scored = []
    for dec_id, title, body in records:
        score = sum(3 for p in patterns if p.search(title)) + sum(
            len(p.findall(body)) for p in patterns
        )
        if score:
            scored.append((score, int(dec_id.split("-")[1]), dec_id, title))
    scored.sort(key=lambda s: (-s[0], -s[1]))
    return [(dec_id, title) for _, _, dec_id, title in scored[:limit]]