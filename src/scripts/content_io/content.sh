#!/usr/bin/env bash
# content.sh - one command for the production content round-trip (D-074).
# Run in WSL from the project root. Nothing writes unless --commit is given.
#
#   content.sh handoff                         rebuild the agent package in src/scripts/tmp/handoff/
#                                              (schema from local code + page targets from prod)
#   content.sh download [--root 3]             page content under --root -> src/scripts/tmp/prod_download/<stamp>.json
#   content.sh import FILE.json [--commit] [--publish] [--local]
#                                              dry run by default; --commit writes drafts; --publish also publishes
#   content.sh publish --from ID [--extra ID,ID] [--commit] [--local]
#                                              publish the latest revision of pages (list only without --commit)
#
# --local runs against the local docker DB instead of prod.
# Prod is reached with `ssh $CONTENT_SSH` (default: render). Scripts and JSON are streamed over the same
# connection, so nothing needs to be deployed or copied to Render first and nothing is left behind.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"   # project root
PKG="$ROOT/src/scripts/content_io"
TMP="$ROOT/src/scripts/tmp"
SSH_HOST="${CONTENT_SSH:-render}"

die() { echo "content.sh: $*" >&2; exit 1; }

# Run a package script on prod. $1 = script name, $2 = env assignments, $3 = optional local file to send along.
# The script (and file) travel in a tar stream; the remote side unpacks into a temp dir, runs, cleans up.
run_prod() {
    local script="$1" envs="$2" file="${3:-}"
    local stage; stage="$(mktemp -d)"
    cp "$PKG/$script" "$stage/"
    [ -n "$file" ] && cp "$file" "$stage/payload.json"
    local rc=0
    tar -C "$stage" -cf - . | ssh "$SSH_HOST" \
        "d=\$(mktemp -d) && tar -xf - -C \$d && cd src && env $envs python manage.py shell < \$d/$script; rc=\$?; rm -rf \$d; exit \$rc" \
        || rc=$?
    rm -rf "$stage"
    return $rc
}

# Run a package script against the local docker DB. Paths are relative to /home/app/web (= src/).
run_local() {
    local script="$1" envs="$2"
    (cd "$ROOT" && docker-compose exec -T python sh -c "cd /home/app/web && env $envs python manage.py shell < scripts/content_io/$script")
}

cmd="${1:-}"; shift || true
case "$cmd" in

handoff)
    out="$TMP/handoff"; mkdir -p "$out"
    echo "[1/2] Schema from local code (docker)..."
    run_local export_import_schema.py "TARGETS=0"
    cp "$ROOT/src/scripts/import_schema/"{import_dictionary.md,import_template.json,import_schema.json} "$out/"
    cp "$PKG/HANDOFF_README.md" "$out/README.md"
    echo "[2/2] Page targets from prod..."
    tar -C "$PKG" -cf - export_import_schema.py | ssh "$SSH_HOST" \
        "d=\$(mktemp -d) && tar -xf - -C \$d && cd src && SCHEMA_OUT=\$d/out python manage.py shell < \$d/export_import_schema.py >&2 && cat \$d/out/import_targets.json; rm -rf \$d" \
        > "$out/import_targets.json.part"
    mv "$out/import_targets.json.part" "$out/import_targets.json"
    echo
    echo "Hand-off package ready: $out"
    ls -l "$out"
    ;;

download)
    root=3
    while [ $# -gt 0 ]; do case "$1" in --root) root="$2"; shift 2;; *) die "unknown option $1";; esac; done
    mkdir -p "$TMP/prod_download"
    dest="$TMP/prod_download/content_root${root}_$(date +%Y-%m-%d_%H%M%S).json"
    tar -C "$PKG" -cf - extract_page_content.py | ssh "$SSH_HOST" \
        "d=\$(mktemp -d) && tar -xf - -C \$d && cd src && ROOT_IDS=$root CONTENT_OUT=\$d/c.json python manage.py shell < \$d/extract_page_content.py >&2 && cat \$d/c.json; rm -rf \$d" \
        > "$dest.part"
    mv "$dest.part" "$dest"
    echo "Saved: $dest"
    ;;

import)
    file="${1:-}"; [ -n "$file" ] || die "usage: content.sh import FILE.json [--commit] [--publish] [--local]"; shift
    [ -f "$file" ] || { [ -f "$TMP/$file" ] && file="$TMP/$file"; } || true
    [ -f "$file" ] || die "file not found: $file"
    envs="" local=0
    while [ $# -gt 0 ]; do case "$1" in
        --commit) envs="$envs COMMIT=1";; --publish) envs="$envs PUBLISH=1";; --local) local=1;;
        *) die "unknown option $1";; esac; shift; done
    if [ $local = 1 ]; then
        abs="$(cd "$(dirname "$file")" && pwd)/$(basename "$file")"
        case "$abs" in "$ROOT/src/"*) rel="${abs#$ROOT/src/}";; *) die "--local needs the file under src/ (e.g. src/scripts/tmp/)";; esac
        run_local import_pages.py "$envs IMPORT_FILE=$rel IMPORT_OUT=scripts/tmp/import_output.txt"
    else
        run_prod import_pages.py "$envs IMPORT_FILE=\$d/payload.json IMPORT_OUT=\$d/import_output.txt" "$file"
    fi
    ;;

publish)
    envs="" local=0 from=""
    while [ $# -gt 0 ]; do case "$1" in
        --from) from="$2"; envs="$envs FROM_ID=$2"; shift;; --extra) envs="$envs EXTRA_IDS=$2"; shift;;
        --commit) envs="$envs COMMIT=1";; --local) local=1;;
        *) die "unknown option $1";; esac; shift; done
    [ -n "$from" ] || [[ "$envs" == *EXTRA_IDS* ]] || die "usage: content.sh publish --from ID [--extra ID,ID] [--commit] [--local]"
    if [ $local = 1 ]; then run_local publish_pages.py "$envs"; else run_prod publish_pages.py "$envs"; fi
    ;;

*)
    sed -n '2,15p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'
    [ -z "$cmd" ] || exit 1
    ;;
esac
