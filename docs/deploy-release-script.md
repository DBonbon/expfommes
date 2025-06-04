# Deploy Release Script Documentation

## Overview

The deploy release script (`deploy-release.sh`) is an automated tool that handles the complete git flow release process for both frontend and backend repositories. It auto-detects the repository context, manages version bumping, and performs all necessary git operations to create and deploy a new release.

## Purpose

This script automates the entire release workflow, eliminating manual steps and ensuring consistency across deployments. It handles:

- Automatic repository type detection (frontend vs backend)
- Semantic version bumping based on latest release tags
- Complete git flow release process
- Branch management and remote synchronization
- Release tagging and documentation

## Project Structure

```
root/
├── .githooks/
│   ├── deploy-release.sh    # Main deployment script
│   └── bump-version.sh      # Version calculation helper
├── src/                     # Backend source code
├── frontend/                # Frontend source code (separate git repo)
└── .gitignore
```

## Usage

### Syntax

```bash
deploy-release.sh "[commit_message]" "[release_notes]"
```

### Parameters

- **commit_message** (required): Description of changes being committed to develop branch
- **release_notes** (required): Detailed notes about the release for git flow finish

### Running from Frontend Directory

```bash
# Navigate to frontend directory
cd frontend/

# Execute release script
../.githooks/deploy-release.sh "change eslintrc rules to warn to enable builds" "eslint warn plus frontend fixes for vercel fresh deploy"
```

### Running from Root Directory

```bash
# Execute from root (for backend releases)
./.githooks/deploy-release.sh "backend API improvements" "Added new endpoints and enhanced error handling"
```

## Example Output

```
$ ../.githooks/deploy-release.sh "change eslintrc rules to warn to enable builds" "eslint warn plus frontend fixes for vercel fresh deploy"

Auto-detected: Frontend repository
Starting release process...
Repository type: frontend
Commit message: change eslintrc rules to warn to enable builds
Release notes: eslint warn plus frontend fixes for vercel fresh deploy
Getting new version...
New version will be: 0.5.3
Committing changes to develop branch...
On branch develop
nothing to commit, working tree clean
No changes to commit
Starting git flow release v0.5.3...
Switched to a new branch 'release/v0.5.3'
Summary of actions:
- A new branch 'release/v0.5.3' was created, based on 'develop'
- You are now on branch 'release/v0.5.3'

Finishing git flow release with notes...
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
Merge made by the 'ort' strategy.
Already on 'main'
Your branch is ahead of 'origin/main' by 2 commits.
Switched to branch 'develop'
Merge made by the 'ort' strategy.
Deleted branch release/v0.5.3 (was ff15864).
Summary of actions:
- Release branch 'release/v0.5.3' has been merged into 'main'
- The release was tagged 'v0.5.3'
- Release tag 'v0.5.3' has been back-merged into 'develop'
- Release branch 'release/v0.5.3' has been locally deleted
- You are now on branch 'develop'

Pushing develop branch to remote...
Enumerating objects: 2, done.
Counting objects: 100% (2/2), done.
Delta compression using up to 16 threads
Compressing objects: 100% (2/2), done.
Writing objects: 100% (2/2), 383 bytes | 11.00 KiB/s, done.
Total 2 (delta 1), reused 0 (delta 0), pack-reused 0
remote: Resolving deltas: 100% (1/1), done.
To github.com:DBonbon/fommes-frontend.git
   ff15864..7417969  develop -> develop

Pushing main branch to remote...
Total 0 (delta 0), reused 0 (delta 0), pack-reused 0
To github.com:DBonbon/fommes-frontend.git
   8a54fbc..f61c5cf  main -> main

Pushing tags to remote...
Enumerating objects: 1, done.
Counting objects: 100% (1/1), done.
Writing objects: 100% (1/1), 195 bytes | 6.00 KiB/s, done.
Total 1 (delta 0), reused 0 (delta 0), pack-reused 0
To github.com:DBonbon/fommes-frontend.git
 * [new tag]         v0.5.3 -> v0.5.3

Returning to develop branch...
Switched to branch 'develop'
✅ Release deployment completed successfully!
Released version: v0.5.3
Branches and tags have been pushed to remote
```

## Process Flow

### 1. Auto-Detection Phase
- Analyzes current directory structure
- Detects repository type (frontend/backend)
- Locates required script files

### 2. Version Management
- Fetches latest release tags from appropriate git remote
- Calculates next semantic version (patch increment)
- Prepares version for git flow process

### 3. Git Flow Release Process
- Commits any pending changes to develop branch
- Executes `git flow release start v[VERSION]`
- Executes `git flow release finish` with provided release notes
- Creates release tag and merges branches

### 4. Remote Synchronization
- Pushes develop branch to remote repository
- Pushes main branch to remote repository  
- Pushes all tags to remote repository
- Returns to develop branch for continued development

## Auto-Detection Logic

The script automatically determines repository context using:

- **Frontend Detection**: 
  - Current directory contains `package.json`
  - Directory path includes "frontend"
  - Working in frontend subdirectory

- **Backend Detection**:
  - Working from root directory
  - No frontend-specific indicators found
  - Default fallback behavior

## Prerequisites

- Git flow extension installed and initialized
- Proper git remotes configured for each repository
- Write permissions to target repositories
- Current branch should be `develop` before execution

## Error Handling

The script includes comprehensive error checking for:
- Missing required arguments
- Git flow command failures
- Remote push failures
- Script file accessibility
- Version calculation errors

## Notes

- Script works with both separate git repositories and monorepo setups
- Semantic versioning follows MAJOR.MINOR.PATCH format
- Release branches are automatically cleaned up after successful completion
- All operations respect existing `.gitignore` rules
- Process can be safely interrupted and resumed if needed