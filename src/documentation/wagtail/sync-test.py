from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import hashlib
import json
import sys
import yaml

HERE = Path(__file__).resolve().parent
CONFIG = HERE / "sources.yaml"
STATE = HERE / "source-state.json"
REPORT = HERE / "review-report-test.md"
ADAPTED_MANIFEST = HERE / "adapted" / "manifest.yaml"

data = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
baseline = json.loads(STATE.read_text(encoding="utf-8"))
adapted = yaml.safe_load(ADAPTED_MANIFEST.read_text(encoding="utf-8"))

adapted_by_upstream = {}

for adapted_id, adapted_unit in adapted.get("units", {}).items():
    for upstream_id in adapted_unit.get("upstream_units", []):
        adapted_by_upstream.setdefault(upstream_id, []).append({
            "id": adapted_id,
            "title": adapted_unit["title"],
            "file": adapted_unit["file"],
        })

base_url = data["upstream"]["base"].rstrip("/") + "/"

baseline_hashes = {}

for unit_id, unit in baseline["units"].items():
    for source in unit["sources"]:
        baseline_hashes[(unit_id, source["source"])] = source["sha256"]

# TEST ONLY: simulate an upstream change in the pages unit.
for key in list(baseline_hashes):
    if key[0] == "pages":
        baseline_hashes[key] = "SIMULATED-OLD-HASH"
        break

results = []
errors = []

for unit_id, unit in data["units"].items():
    for source in unit["sources"]:
        url = base_url + source.strip("/") + "/"

        request = Request(
            url,
            headers={"User-Agent": "Fommes-Wagtail-Documentation-Sync/1.0"},
        )

        try:
            with urlopen(request, timeout=30) as response:
                content = response.read()
        except (HTTPError, URLError, TimeoutError) as exc:
            errors.append({
                "unit": unit_id,
                "source": source,
                "url": url,
                "error": str(exc),
            })
            continue

        current_hash = hashlib.sha256(content).hexdigest()
        reviewed_hash = baseline_hashes.get((unit_id, source))

        if reviewed_hash is None:
            status = "NEW"
        elif current_hash == reviewed_hash:
            status = "UNCHANGED"
        else:
            status = "CHANGED"

        results.append({
            "unit": unit_id,
            "title": unit["title"],
            "source": source,
            "url": url,
            "status": status,
            "reviewed_hash": reviewed_hash,
            "current_hash": current_hash,
        })

changed_units = sorted({
    item["unit"]
    for item in results
    if item["status"] in {"CHANGED", "NEW"}
})

lines = [
    "# Wagtail Upstream Review Report",
    "",
    f"Reviewed baseline: `{baseline.get('upstream', 'unknown')}`",
    f"Current upstream: `{data['upstream']['base']}`",
    "",
]

if errors:
    lines.extend([
        "## Fetch errors",
        "",
    ])

    for item in errors:
        lines.append(
            f"- **{item['unit']}** — `{item['source']}` — {item['error']}"
        )

    lines.append("")

if changed_units:
    lines.extend([
        "## Review required",
        "",
    ])

    for unit_id in changed_units:
        title = data["units"][unit_id]["title"]
        lines.append(f"### {unit_id} — {title}")
        lines.append("")

        for item in results:
            if item["unit"] == unit_id and item["status"] != "UNCHANGED":
                lines.append(
                    f"- **{item['status']}** `{item['source']}`"
                )

        affected = adapted_by_upstream.get(unit_id, [])

        if affected:
            lines.append("")
            lines.append("**Review adapted Fommes units:**")
            lines.append("")

            for guide in affected:
                lines.append(
                    f"- **{guide['title']}** — `adapted/{guide['file']}`"
                )
        else:
            excluded = adapted.get("excluded_current_units", {}).get(unit_id)
            if excluded:
                lines.append("")
                lines.append(
                    "**No current adapted unit.** "
                    "Review the exclusion decision for this upstream unit."
                )
            else:
                lines.append("")
                lines.append(
                    "**No adapted mapping found.** "
                    "Review `adapted/manifest.yaml`."
                )

        lines.append("")
else:
    lines.extend([
        "## Status",
        "",
        "No selected upstream Wagtail sources have changed.",
        "",
    ])

lines.extend([
    "## Source status",
    "",
])

for unit_id, unit in data["units"].items():
    unit_results = [x for x in results if x["unit"] == unit_id]

    if not unit_results:
        continue

    if any(x["status"] in {"CHANGED", "NEW"} for x in unit_results):
        status = "REVIEW REQUIRED"
    else:
        status = "OK"

    lines.append(f"- **{unit_id}** — {status}")

REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")

print(f"Wrote {REPORT}")
print(f"Checked sources: {len(results)}")
print(f"Changed units: {len(changed_units)}")
print(f"Fetch errors: {len(errors)}")

if changed_units:
    print("")
    print("Review required:")

    for unit_id in changed_units:
        print(f"  - upstream: {unit_id}")

        affected = adapted_by_upstream.get(unit_id, [])

        if affected:
            for guide in affected:
                print(
                    f"      adapted: {guide['title']} "
                    f"(adapted/{guide['file']})"
                )
        elif unit_id in adapted.get("excluded_current_units", {}):
            print("      adapted: none — review exclusion decision")
        else:
            print("      adapted: none — mapping missing")

if errors:
    sys.exit(2)
