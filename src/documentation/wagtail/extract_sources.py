from pathlib import Path
import html
import re
import yaml

HERE = Path(__file__).resolve().parent
CONFIG = HERE / "sources.yaml"
OUTPUT = HERE / "selected-sources.md"

data = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
root = HERE / data["upstream"]["local_root"]

parts = [
    "# Selected Wagtail Editor Guide Sources",
    "",
]

for unit_id, unit in data["units"].items():
    parts.extend([
        f"## {unit['title']}",
        "",
        f"Unit: `{unit_id}`",
        "",
    ])

    for source in unit["sources"]:
        source_path = root / source

        if source_path.is_dir():
            source_path = source_path / "index.html"

        raw = source_path.read_text(encoding="utf-8")

        # The /markdown/ endpoint is returned inside a minimal HTML wrapper.
        # Extract the page body while preserving readable source text.
        match = re.search(
            r"<body[^>]*>(.*?)</body>",
            raw,
            flags=re.IGNORECASE | re.DOTALL,
        )
        content = match.group(1) if match else raw

        content = re.sub(r"<script\b.*?</script>", "", content,
                         flags=re.IGNORECASE | re.DOTALL)
        content = re.sub(r"<style\b.*?</style>", "", content,
                         flags=re.IGNORECASE | re.DOTALL)
        content = re.sub(r"<[^>]+>", "", content)
        content = html.unescape(content)
        content = re.sub(r"\n[ \t]+\n", "\n\n", content)
        content = re.sub(r"\n{3,}", "\n\n", content).strip()

        parts.extend([
            f"### Upstream: {source}",
            "",
            content,
            "",
        ])

OUTPUT.write_text("\n".join(parts), encoding="utf-8")
print(f"Wrote {OUTPUT}")
