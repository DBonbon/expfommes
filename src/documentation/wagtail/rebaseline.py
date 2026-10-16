from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import argparse
import hashlib
import json
import sys
import yaml

HERE = Path(__file__).resolve().parent
CONFIG = HERE / "sources.yaml"
STATE = HERE / "source-state.json"


def fetch(url):
    request = Request(
        url,
        headers={"User-Agent": "Fommes-Wagtail-Documentation-Sync/1.0"},
    )
    with urlopen(request, timeout=30) as response:
        return response.read()


def main():
    parser = argparse.ArgumentParser(
        description="Mark selected Wagtail documentation units as reviewed."
    )
    parser.add_argument(
        "units",
        nargs="+",
        help="Upstream unit IDs to rebaseline, for example: pages images",
    )
    args = parser.parse_args()

    config = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    state = json.loads(STATE.read_text(encoding="utf-8"))

    unknown = [unit for unit in args.units if unit not in config["units"]]
    if unknown:
        print("Unknown upstream unit(s):")
        for unit in unknown:
            print(f"  - {unit}")
        return 1

    base_url = config["upstream"]["base"].rstrip("/") + "/"

    state_units = state.setdefault("units", {})

    for unit_id in args.units:
        config_unit = config["units"][unit_id]
        reviewed_sources = []

        print(f"Reviewing baseline for: {unit_id}")

        for source in config_unit["sources"]:
            url = base_url + source.strip("/") + "/"

            try:
                content = fetch(url)
            except (HTTPError, URLError, TimeoutError) as exc:
                print(f"  ERROR {source}: {exc}")
                return 2

            digest = hashlib.sha256(content).hexdigest()

            reviewed_sources.append({
                "source": source,
                "sha256": digest,
            })

            print(f"  OK {source}")

        state_units[unit_id] = {
            "title": config_unit["title"],
            "sources": reviewed_sources,
        }

    state["upstream"] = config["upstream"]["base"]

    STATE.write_text(
        json.dumps(state, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print("")
    print(f"Updated reviewed baseline: {STATE}")
    print("Re-run sync.py to confirm that no reviewed changes remain.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
