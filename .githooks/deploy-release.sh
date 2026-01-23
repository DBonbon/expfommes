#!/bin/sh
# Deploy release script that works from either root or frontend directory
# Auto-detects context and performs complete git flow release process
#
# Usage: deploy-release.sh [commit_message] [release_notes]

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

# Auto-detect repository type based on current directory
# Check if we're in a subdirectory that contains frontend files
if [ -d "$CURRENT_DIR" ] && [ "$CURRENT_DIR" != "$ROOT_DIR" ]; then
    # We're in a subdirectory, check if it's frontend-related
    if echo "$CURRENT_DIR" | grep -q "frontend" || [ -f "$CURRENT_DIR/package.json" ]; then
        REPO_TYPE="frontend"
        echo "Auto-detected: Frontend repository"
    else
        REPO_TYPE="backend"
        echo "Auto-detected: Backend repository (subdirectory)"
    fi
elif [ -f "$CURRENT_DIR/package.json" ] && [ -d "$CURRENT_DIR/../src" ]; then
    # We're in root but frontend files are present
    REPO_TYPE="frontend"
    echo "Auto-detected: Frontend repository"
else
    # Default to backend for root directory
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

# Make sure the script is executable
chmod +x "$BUMP_SCRIPT"

echo "Starting release process..."
echo "Repository type: $REPO_TYPE"
echo "Commit message: $COMMIT_MESSAGE"
echo "Release notes: $RELEASE_NOTES"

# Step 1: Get the new version from bump-version.sh
echo "Getting new version..."
NEW_VERSION_OUTPUT=$("$BUMP_SCRIPT" "$REPO_TYPE" 2>&1)
NEW_VERSION=$(echo "$NEW_VERSION_OUTPUT" | grep "New version:" | cut -d: -f2 | tr -d ' ')

if [ -z "$NEW_VERSION" ]; then
    echo "Error: Could not determine new version"
    echo "$NEW_VERSION_OUTPUT"
    exit 1
fi

echo "New version will be: $NEW_VERSION"

# Step 2: Commit current changes to develop branch
echo "Committing changes to develop branch..."
git add .
git commit -m "$COMMIT_MESSAGE" || echo "No changes to commit"

# Step 3: Start git flow release
echo "Starting git flow release v$NEW_VERSION..."
git flow release start "v$NEW_VERSION"

if [ $? -ne 0 ]; then
    echo "Error: Failed to start git flow release"
    exit 1
fi

# Step 4: Finish git flow release
echo "Finishing git flow release with notes..."
git flow release finish -m "$RELEASE_NOTES" "v$NEW_VERSION"

if [ $? -ne 0 ]; then
    echo "Error: Failed to finish git flow release"
    exit 1
fi

# Step 5: Push develop branch
echo "Pushing develop branch to remote..."
git checkout develop
git push origin develop

# Step 6: Push main branch  
echo "Pushing main branch to remote..."
git checkout main
git push origin main

# Step 7: Push tags
echo "Pushing tags to remote..."
git push origin --tags

# Step 8: Return to develop branch
echo "Returning to develop branch..."
git checkout develop

echo "✅ Release deployment completed successfully!"
echo "Released version: v$NEW_VERSION"
echo "Branches and tags have been pushed to remote"