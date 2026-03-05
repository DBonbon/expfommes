#!/bin/sh
# Determines the next version based on the latest release from the appropriate git remote
# This script only calculates the version - it doesn't create tags (that's done by git flow)
#
# Usage: bump-version.sh [backend|frontend]
#
# Arguments:
# $1 - Repository type: "backend" or "frontend"

REPO_TYPE=$1

if [ -z "$REPO_TYPE" ]; then
    echo "Error: Repository type required (backend or frontend)"
    echo "Usage: bump-version.sh [backend|frontend]"
    exit 1
fi

# Determine the working directory based on repo type
if [ "$REPO_TYPE" = "backend" ]; then
    # For backend, work from root directory
    WORK_DIR=$(git rev-parse --show-toplevel)
    cd "$WORK_DIR"
elif [ "$REPO_TYPE" = "frontend" ]; then
    # For frontend, work from frontend directory if it exists as separate repo
    # Otherwise work from root (for monorepo setups)
    ROOT_DIR=$(git rev-parse --show-toplevel)
    if [ -d "$ROOT_DIR/frontend" ] && [ -d "$ROOT_DIR/frontend/.git" ]; then
        WORK_DIR="$ROOT_DIR/frontend"
        cd "$WORK_DIR"
    else
        # Frontend is part of main repo, but we're in frontend context
        WORK_DIR="$ROOT_DIR"
        cd "$WORK_DIR"
    fi
else
    echo "Error: Invalid repository type. Use 'backend' or 'frontend'"
    exit 1
fi

# Fetch the latest release tag from the current git remote
echo "Fetching latest release for $REPO_TYPE repository..."
git fetch --tags || {
  echo "ERROR: Could not fetch tags"
  exit 1
}

# Get the latest release tag
LATEST_TAG=$(git tag --sort=-v:refname | head -n 1 2>/dev/null)

if [ -z "$LATEST_TAG" ]; then
    echo "No existing tags found. Starting with version 0.1.0"
    NEW_VERSION="0.1.0"
else
    echo "Latest release: $LATEST_TAG"
    
    # Remove 'v' prefix if present
    VERSION_NUMBER=${LATEST_TAG#"v"}
    
    # Split version into parts (assumes semantic versioning: major.minor.patch)
    MAJOR=$(echo $VERSION_NUMBER | cut -d. -f1)
    MINOR=$(echo $VERSION_NUMBER | cut -d. -f2)  
    PATCH=$(echo $VERSION_NUMBER | cut -d. -f3)
    
    # Handle case where patch might be empty or non-numeric
    if [ -z "$PATCH" ] || ! echo "$PATCH" | grep -q '^[0-9]\+$'; then
        PATCH=0
    fi
    
    # Increment patch version
    PATCH=$((PATCH + 1))
    NEW_VERSION="$MAJOR.$MINOR.$PATCH"
fi

echo "New version: $NEW_VERSION"

# Return the version for use by deploy-release.sh
exit 0