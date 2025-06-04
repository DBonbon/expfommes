#!/bin/bash
# emergency_rollback.sh
# Complete emergency rollback (code + database)

set -e

if [ "$#" -ne 2 ]; then
    echo "Usage: $0 <git_tag> <migration_target>"
    echo "Example: $0 v1.0-stable myapp.0024"
    exit 1
fi

readonly GIT_TAG=$1
readonly MIGRATION_TARGET=$2

echo "EMERGENCY ROLLBACK"
echo "=================="
echo "Git tag: $GIT_TAG"
echo "Migration target: $MIGRATION_TARGET"
echo ""

read -p "This will rollback both code and database. Continue? [y/N] " -n 1 -r
echo

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Emergency rollback cancelled."
    exit 1
fi

# Step 1: Backup current state
echo "1. Creating emergency backup..."
./backup_render_db.sh

# Step 2: Rollback database
echo "2. Rolling back database..."
IFS='.' read -ra ADDR <<< "$MIGRATION_TARGET"
APP_NAME=${ADDR[0]}
MIGRATION_NUM=${ADDR[1]}

./rollback_migration.sh $APP_NAME $MIGRATION_NUM

# Step 3: Rollback code
echo "3. Rolling back code..."
git checkout $GIT_TAG

echo "Emergency rollback complete!"
echo "Remember to:"
echo "1. Restart your local development server"
echo "2. Deploy the rollback to production if needed"
echo "3. Monitor application health"