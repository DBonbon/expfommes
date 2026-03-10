#!/bin/sh
# Deploy release script that works from either root or frontend directory
# Auto-detects context and performs complete git flow release process
#
# Usage: deploy-release.sh [commit_message] [release_notes]
# 
# future when other developpers are invovled, 
# we should add a check-sync step before doing anything, to prevent accidental overwrites of remote changes. For now, this is a solo project so we can skip that.
# 
# currently it :
# --force-with-lease first: safe, protects against accidental teammate overwrite
# If that fails (meaning someone pushed since your fetch) → warns you explicitly, then forces anyway (since you're sole dev for now)
# When you have teammates, remove the fallback --force line and let it abort instead

COMMIT_MESSAGE="$1"
RELEASE_NOTES="$2"

if [ -z "$COMMIT_MESSAGE" ]; then
    echo "Error: Commit message required"
    echo "Usage: deploy-release.sh [commit_message] [release_notes]"
    exit 1
fi

if [ -z "$RELEASE_NOTES" ]; then
    echo "Error: Release notes required"
    echo "Usage: deploy-release.sh [commit_message] [release_notes]"
    exit 1
fi

# Get the current working directory and git root
CURRENT_DIR=$(pwd)
ROOT_DIR=$(git rev-parse --show-toplevel)

# Auto-detect repository type
if [ -d "$CURRENT_DIR" ] && [ "$CURRENT_DIR" != "$ROOT_DIR" ]; then
    if echo "$CURRENT_DIR" | grep -q "frontend" || [ -f "$CURRENT_DIR/package.json" ]; then
        REPO_TYPE="frontend"
        echo "Auto-detected: Frontend repository"
    else
        REPO_TYPE="backend"
        echo "Auto-detected: Backend repository (subdirectory)"
    fi
elif [ -f "$CURRENT_DIR/package.json" ] && [ -d "$CURRENT_DIR/../src" ]; then
    REPO_TYPE="frontend"
    echo "Auto-detected: Frontend repository"
else
    REPO_TYPE="backend"
    echo "Auto-detected: Backend repository"
fi

# Find bump-version.sh script
SCRIPT_DIR=$(dirname "$0")
if [ -f "$ROOT_DIR/.githooks/bump-version.sh" ]; then
    BUMP_SCRIPT="$ROOT_DIR/.githooks/bump-version.sh"
elif [ -f "$SCRIPT_DIR/bump-version.sh" ]; then
    BUMP_SCRIPT="$SCRIPT_DIR/bump-version.sh"
else
    echo "Error: Cannot find bump-version.sh script"
    exit 1
fi

chmod +x "$BUMP_SCRIPT"

# ── ALARM: check sync before doing anything ──────────────────────────────────
echo "Checking sync status before release..."
git fetch origin   # refresh remote knowledge, touches nothing local

for BRANCH in develop main; do
    LOCAL=$(git rev-parse $BRANCH)
    REMOTE=$(git rev-parse origin/$BRANCH 2>/dev/null)
    if [ -z "$REMOTE" ]; then
        echo "⚠️  $BRANCH: no remote tracking branch found"
        continue
    fi
    BASE=$(git merge-base $BRANCH origin/$BRANCH)
    if [ "$LOCAL" = "$REMOTE" ]; then
        echo "✅ $BRANCH: in sync"
    elif [ "$LOCAL" = "$BASE" ]; then
        echo "🚨 $BRANCH: remote is AHEAD of local — aborting. Fix manually first."
        exit 1
    elif [ "$REMOTE" = "$BASE" ]; then
        echo "⚠️  $BRANCH: local is ahead of remote (normal, will push)"
    else
        echo "🚨 $BRANCH: DIVERGED — aborting. Fix manually with --force if intended."
        exit 1
    fi
done
# ─────────────────────────────────────────────────────────────────────────────

echo "Starting release process..."
echo "Repository type: $REPO_TYPE"
echo "Commit message: $COMMIT_MESSAGE"
echo "Release notes: $RELEASE_NOTES"

# Step 1: Get new version
echo "Getting new version..."
NEW_VERSION_OUTPUT=$("$BUMP_SCRIPT" "$REPO_TYPE" 2>&1)
NEW_VERSION=$(echo "$NEW_VERSION_OUTPUT" | grep "New version:" | cut -d: -f2 | tr -d ' ')

if [ -z "$NEW_VERSION" ]; then
    echo "Error: Could not determine new version"
    echo "$NEW_VERSION_OUTPUT"
    exit 1
fi
echo "New version will be: $NEW_VERSION"

# Step 2: Commit current changes to develop
echo "Committing changes to develop branch..."
git add .
git commit -m "$COMMIT_MESSAGE" || echo "No changes to commit"

# ── NEW: push develop immediately after commit ──
echo "Pushing develop before release start..."
git push origin develop --force-with-lease
# ───────────────────────────────────────────────

# Step 3: Start git flow release
echo "Starting git flow release v$NEW_VERSION..."
git flow release start "v$NEW_VERSION"
if [ $? -ne 0 ]; then
    echo "Error: Failed to start git flow release"
    exit 1
fi

# Step 4: Finish git flow release (merges into main + back into develop)
echo "Finishing git flow release..."
git flow release finish -m "$RELEASE_NOTES" "v$NEW_VERSION"
if [ $? -ne 0 ]; then
    echo "Error: Failed to finish git flow release"
    exit 1
fi

# Step 5: Push develop — local always wins
echo "Pushing develop branch..."
git checkout develop
git push origin develop --force-with-lease
if [ $? -ne 0 ]; then
    echo "⚠️  force-with-lease rejected (someone else pushed). Forcing..."
    git push origin develop --force
fi

# Step 6: Push main — local always wins
echo "Pushing main branch..."
git checkout main
git push origin main --force-with-lease
if [ $? -ne 0 ]; then
    echo "⚠️  force-with-lease rejected (someone else pushed). Forcing..."
    git push origin main --force
fi

# Step 7: Push tags
echo "Pushing tags..."
git push origin --tags --force

# Step 8: Return to develop
git checkout develop

echo "✅ Release deployment completed successfully!"
echo "Released version: v$NEW_VERSION"