from pathlib import Path
import sys
import yaml

HERE = Path(__file__).resolve().parent
CONFIG = HERE / "sources.yaml"

data = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))

root = HERE / data["upstream"]["local_root"]

errors = []

for unit_id, unit in data["units"].items():
    print(f"\n{unit_id}: {unit['title']}")

    for source in unit["sources"]:
        path = root / source

        if path.is_dir():
            files = sorted(p for p in path.iterdir() if p.is_file())

            if files:
                print(f"  OK  {source}")
                for file in files:
                    print(f"      {file.name}")
            else:
                print(f"  EMPTY  {source}")
                errors.append(source)

        elif path.is_file():
            print(f"  OK  {source}")

        else:
            print(f"  MISSING  {source}")
            errors.append(source)

if errors:
    print(f"\nFAILED: {len(errors)} source(s) unavailable.")
    sys.exit(1)

print("\nAll declared Wagtail sources are available.")
