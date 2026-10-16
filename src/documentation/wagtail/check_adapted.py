from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parent
ADAPTED = ROOT / "adapted"
MANIFEST = ADAPTED / "manifest.yaml"
SOURCES = ROOT / "sources.yaml"
REGISTER = ADAPTED / "review-register.yaml"


def load_yaml(path):
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def main():
    errors = []

    manifest = load_yaml(MANIFEST)
    sources = load_yaml(SOURCES)
    register = load_yaml(REGISTER)

    adapted_units = manifest.get("units", {})
    upstream_units = sources.get("units", {})
    excluded = manifest.get("excluded_current_units", {})

    # 1. Every adapted unit must point to a real, non-empty Markdown file.
    declared_files = set()

    for unit, data in adapted_units.items():
        filename = data.get("file")
        if not filename:
            errors.append(f"{unit}: no adapted file declared")
            continue

        declared_files.add(filename)
        path = ADAPTED / filename

        if not path.exists():
            errors.append(f"{unit}: missing {filename}")
        elif not path.read_text(encoding="utf-8").strip():
            errors.append(f"{unit}: {filename} is empty")

        # 2. Every upstream unit referenced by an adapted unit must exist.
        for source_unit in data.get("upstream_units", []):
            if source_unit not in upstream_units:
                errors.append(
                    f"{unit}: unknown upstream unit {source_unit!r}"
                )

    # 3. No undeclared Markdown guide files.
    actual_files = {p.name for p in ADAPTED.glob("*.md")}
    undeclared = actual_files - declared_files

    for filename in sorted(undeclared):
        errors.append(f"undeclared adapted Markdown file: {filename}")

    # 4. Every selected upstream unit must be either adapted or explicitly excluded.
    covered_upstream = {
        source_unit
        for data in adapted_units.values()
        for source_unit in data.get("upstream_units", [])
    }

    accounted_for = covered_upstream | set(excluded)

    for unit in sorted(set(upstream_units) - accounted_for):
        errors.append(
            f"upstream unit {unit!r} is neither adapted nor explicitly excluded"
        )

    # 5. Excluded upstream units must actually exist.
    for unit in excluded:
        if unit not in upstream_units:
            errors.append(
                f"excluded unit {unit!r} does not exist in sources.yaml"
            )

    # 6. Review register must exist and contain an items mapping.
    if not isinstance(register.get("items"), dict):
        errors.append("review-register.yaml has no valid 'items' mapping")

    if errors:
        print("Adapted Wagtail guide: FAILED")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("Adapted Wagtail guide: OK")
    print(f"Adapted units: {len(adapted_units)}")
    print(f"Selected upstream units: {len(upstream_units)}")
    print(f"Explicitly excluded current units: {len(excluded)}")
    print(f"Review-register items: {len(register['items'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
