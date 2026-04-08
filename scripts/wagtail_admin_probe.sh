#!/usr/bin/env bash
set -Eeuo pipefail

OUT="./wagtail_admin_probe_report.txt"
ROOT="${1:-./src}"

: > "$OUT"

say() {
  printf "%s\n" "$*" >> "$OUT"
}

section() {
  say
  say "### $1"
}

say "Wagtail admin fast probe (no rg)"
say "Generated: $(date -Iseconds)"
say "PWD: $(pwd)"
say "ROOT: $ROOT"

# Limit search depth and file types for speed
PY_FILES=$(find "$ROOT" -type f -name "*.py" 2>/dev/null)
JS_CSS_FILES=$(find "$ROOT" -type f \( -name "*.js" -o -name "*.css" \) 2>/dev/null)

section "1) wagtail_hooks.py files"
find "$ROOT" -type f -name "wagtail_hooks.py" 2>/dev/null >> "$OUT" || say "NONE"

section "2) wagtailadmin template overrides"
find "$ROOT" -type f -path "*/templates/wagtailadmin/*" 2>/dev/null >> "$OUT" || say "NONE"

section "3) admin-related static files (filtered)"
echo "$JS_CSS_FILES" | grep -E "(admin|wagtail)" >> "$OUT" || say "NONE"

section "4) admin customization symbols (python only)"
echo "$PY_FILES" | xargs grep -nE \
  "register_page_header_buttons|construct_page_action_menu|register_page_listing_buttons|register_page_listing_more_buttons|construct_page_listing_buttons|insert_global_admin_css|insert_global_admin_js|insert_editor_js|register_admin_viewset|register_admin_urls|edit_handler|TabbedInterface|ObjectList" \
  2>/dev/null >> "$OUT" || say "NONE"

section "5) privacy/runtime symbols"
(
  echo "$PY_FILES"
  echo "$JS_CSS_FILES"
) | xargs grep -nE "privacy|PageViewRestriction|PasswordViewRestrictionForm" \
  2>/dev/null >> "$OUT" || say "NONE"

section "6) page subclasses"
echo "$PY_FILES" | xargs grep -nE "class .*Page\(" 2>/dev/null >> "$OUT" || say "NONE"

section "7) minimal settings hits"
echo "$PY_FILES" | xargs grep -nE "INSTALLED_APPS|wagtail.admin|TEMPLATES|WAGTAIL_" \
  2>/dev/null >> "$OUT" || say "NONE"

section "8) runtime summary"
MANAGE_FILE=$(find . -name manage.py 2>/dev/null | head -n 1 || true)
if [ -n "$MANAGE_FILE" ]; then
  PROJ_DIR="$(dirname "$MANAGE_FILE")"
  (
    cd "$PROJ_DIR"
    python manage.py shell -c "
from wagtail import VERSION as WAGTAIL_VERSION
print('WAGTAIL_VERSION=', WAGTAIL_VERSION)
from wagtail.models import PageViewRestriction
print('PAGEVIEWRESTRICTION_COUNT=', PageViewRestriction.objects.count())
" 2>/dev/null
  ) >> "$OUT" || say "RUNTIME_FAILED"
else
  say "NO_MANAGE_PY"
fi

echo "Done. Wrote $OUT"