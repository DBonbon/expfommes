#!/bin/bash

python3 - <<'EOF'
import urllib.request
import json
import os

base = "http://localhost:8081"
api  = f"{base}/wt/api/nextjs/v1/page_by_path/?html_path="

all_slugs = {
    "/en/about/opportunity/": [],
    "/en/about/tools/": [
        "/en/about/tools/publication/",
        "/en/about/tools/enterprise-collaboration/",
    ],
    "/en/about/what-you-get/": [
        "/en/about/what-you-get/publication/",
        "/en/about/what-you-get/enterprise/",
        "/en/about/what-you-get/interactive/",
    ],
}

def fetch(url):
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read())

results = []
for slug, children in all_slugs.items():
    try:
        page = fetch(f"{api}{slug}")
        entry = {"slug": slug, "data": page, "children": []}
        print(f"OK: {slug}")
        for cslug in children:
            try:
                child = fetch(f"{api}{cslug}")
                entry["children"].append({"slug": cslug, "data": child})
                print(f"  OK child: {cslug}")
            except Exception as e:
                print(f"  FAILED child: {cslug} — {e}")
        results.append(entry)
    except Exception as e:
        print(f"FAILED: {slug} — {e}")

os.makedirs("content/api", exist_ok=True)
with open("content/api/tools.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print("\nDone → content/api/tools.json")
EOF