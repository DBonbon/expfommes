#!/usr/bin/env bash
# src/scripts/sync-backend-context.sh  (WSL)  -- frontend-sync pipeline, D-075
#
# 1. Regenerates src/meta/upload/backend-manifest.json from the running backend
#    (page types, their API fields, page_kind, StreamField blocks).
#    The file is only rewritten when the content changed.
# 2. Runs the frontend parity check against it (frontend/, if present).
#
# Usage, from anywhere:
#   src/scripts/sync-backend-context.sh                # sync + parity check
#   src/scripts/sync-backend-context.sh --no-parity    # sync only
#   src/scripts/sync-backend-context.sh --source-dump  # also write backend-source-export.txt
#
# Exit code: 0 = in sync, 1 = parity problems, other = sync failed.
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
SRC="$PROJECT_ROOT/src"
MANIFEST="$SRC/meta/upload/backend-manifest.json"
PARITY=1
DUMP=0
for arg in "$@"; do
  case "$arg" in
    --no-parity) PARITY=0 ;;
    --source-dump) DUMP=1 ;;
    *) echo "Unknown option: $arg" >&2; exit 2 ;;
  esac
done

cd "$PROJECT_ROOT"
echo "== Backend manifest"
if [ -n "$(docker-compose ps -q python 2>/dev/null)" ]; then
  docker-compose exec -T python python manage.py export_manifest
else
  docker-compose run --rm --no-deps --entrypoint "" python python manage.py export_manifest
fi

if [ "$DUMP" = 1 ]; then
  OUT="$SRC/meta/upload/backend-source-export.txt"
  : > "$OUT"
  ( cd "$SRC" && find . -name '*.py' -not -name '__init__.py' -not -name '*.bak*' \
      -not -path '*__pycache__*' -not -path '*migrations*' -not -path '*htmlcov*' -not -path '*/tests/*' \
      | sort | while read -r f; do
          printf '# ===== %s =====\n' "${f#./}" >> "$OUT"; cat "$f" >> "$OUT"; printf '\n' >> "$OUT"
        done )
  echo "Source dump: $OUT"
fi

if [ "$PARITY" = 1 ]; then
  if [ -f "$PROJECT_ROOT/frontend/scripts/diff-backend-frontend.js" ]; then
    echo
    echo "== Frontend parity"
    node "$PROJECT_ROOT/frontend/scripts/diff-backend-frontend.js" "$MANIFEST"
  else
    echo "frontend/ not found: run 'npm run parity' in the frontend repo."
  fi
fi
