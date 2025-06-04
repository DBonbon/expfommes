#!/bin/bash
# rollback_migration.sh
# Emergency migration rollback

set -e

if [ "$#" -ne 2 ]; then
    echo "Usage: $0 <app_name> <migration_number>"
    echo "Example: $0 myapp 0024"
    exit 1
fi

readonly APP_NAME=$1
readonly MIGRATION_NUM=$2

src_dir="$(cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd)/../src"

# Detect Python environment (your existing logic)
if test -f "$src_dir/.env" || test -f "$src_dir/.env.local"
then
    if [[ "$VIRTUAL_ENV" == "" ]]; then
        echo "Warning: No active virtualenv found"
    fi
    manage_command="python $src_dir/manage.py"
else
    manage_command="docker-compose exec python ./manage.py"
fi

echo "Current migration state:"
$manage_command showmigrations $APP_NAME

echo "Rolling back $APP_NAME to migration $MIGRATION_NUM..."
read -p "Are you sure? This may cause data loss! [y/N] " -n 1 -r
echo

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Rollback cancelled."
    exit 1
fi

# Create backup before rollback
echo "Creating backup before rollback..."
./backup_render_db.sh

echo "Performing rollback..."
$manage_command migrate $APP_NAME $MIGRATION_NUM

echo "New migration state:"
$manage_command showmigrations $APP_NAME

echo "Rollback complete!"
