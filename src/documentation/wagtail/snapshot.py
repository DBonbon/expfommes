from pathlib import Path
import hashlib
import json
import yaml

HERE = Path(__file__).resolve().parent
CONFIG = HERE / "sources.yaml"
OUTPUT = HERE / "source-state.json"

data = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
root = HERE / data["upstream"]["local_root"]

state = {
    "schema_version": 1,
    "upstream": data["upstream"]["base"],
    "units": {},
}

for unit_id, unit in data["units"].items():
    sources = []

    for source in unit["sources"]:
        path = root / source

        if path.is_dir():
            path = path / "index.html"

        content = path.read_bytes()

        sources.append({
            "source": source,
            "sha256": hashlib.sha256(content).hexdigest(),
        })

    state["units"][unit_id] = {
        "title": unit["title"],
        "sources": sources,
    }

OUTPUT.write_text(
    json.dumps(state, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8",
)

print(f"Wrote {OUTPUT}")
print(f"Units: {len(state['units'])}")
print(f"Sources: {sum(len(u['sources']) for u in state['units'].values())}")
