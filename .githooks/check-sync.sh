#!/bin/sh
# Checks if local and remote are misaligned. Informs only, never acts.

git fetch origin   # refresh knowledge of remote, touches nothing local

BRANCHES="develop main"

for BRANCH in $BRANCHES; do
    LOCAL=$(git rev-parse $BRANCH)
    REMOTE=$(git rev-parse origin/$BRANCH)
    BASE=$(git merge-base $BRANCH origin/$BRANCH)

    if [ "$LOCAL" = "$REMOTE" ]; then
        echo "✅ $BRANCH: perfectly in sync"
    elif [ "$LOCAL" = "$BASE" ]; then
        echo "⚠️  $BRANCH: remote is AHEAD of local (you are behind)"
    elif [ "$REMOTE" = "$BASE" ]; then
        echo "⚠️  $BRANCH: local is AHEAD of remote (just push)"
    else
        echo "🚨 $BRANCH: DIVERGED — local and remote have different histories"
    fi
done