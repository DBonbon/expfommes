from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent

checks = [
    ("Adapted guide consistency", HERE / "check_adapted.py"),
    ("Wagtail upstream changes", HERE / "sync.py"),
]

failed = False

for title, script in checks:
    print("")
    print(f"=== {title} ===")

    result = subprocess.run(
        [sys.executable, str(script)],
        cwd=HERE.parent.parent,
    )

    if result.returncode != 0:
        failed = True

print("")
if failed:
    print("Wagtail documentation check: FAILED")
    sys.exit(1)

print("Wagtail documentation check: OK")
