import os
import shutil

# Configuration
PROJECT_ROOT = '.'                          # current directory
DEST_FOLDER = 'all_images'                  # destination folder relative to current dir
PREFIX_LENGTH = 20                          # number of characters to match on

ALLOWED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp', '.gif'}

# Ensure destination folder exists
os.makedirs(DEST_FOLDER, exist_ok=True)

# Build set of existing name prefixes in destination folder
existing_prefixes = set()
for fname in os.listdir(DEST_FOLDER):
    if os.path.splitext(fname)[1].lower() in ALLOWED_EXTENSIONS:
        existing_prefixes.add(fname.lower()[:PREFIX_LENGTH])

# Walk through project directory
copied = 0
for dirpath, dirnames, filenames in os.walk(PROJECT_ROOT):
    # Skip the destination folder itself to avoid infinite loop
    if os.path.abspath(dirpath).startswith(os.path.abspath(DEST_FOLDER)):
        continue
    for fname in filenames:
        ext = os.path.splitext(fname)[1].lower()
        if ext in ALLOWED_EXTENSIONS:
            prefix = fname.lower()[:PREFIX_LENGTH]
            if prefix not in existing_prefixes:
                src_path = os.path.join(dirpath, fname)
                dest_path = os.path.join(DEST_FOLDER, fname)
                shutil.copy2(src_path, dest_path)
                existing_prefixes.add(prefix)
                copied += 1

print(f"✅ Copied {copied} new image(s) to ./{DEST_FOLDER}/")
