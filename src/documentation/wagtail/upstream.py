import json
from pathlib import Path

import wagtail


STATE_PATH = Path("documentation/wagtail/upstream-state.json")


def main():
    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))

    installed = wagtail.__version__
    reviewed = state.get("reviewed_version")

    print(f"Installed Wagtail: {installed}")
    print(f"Guide reviewed against: {reviewed}")

    if installed == reviewed:
        print("Status: OK")
    else:
        print("Status: REVIEW REQUIRED")


main()
