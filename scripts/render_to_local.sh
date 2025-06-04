#!/bin/bash
#
# Syncs database from Render.com to local development
# Adapted from your original prod_to_local.sh
set -e

readonly DB_WAIT_TIME=20
readonly LOCAL_DOMAIN=fommes.org.test:8081

# Render.com database connection
readonly RENDER_DB_URL="postgresql://fommes_user:REMOVED@dpg-d0uqmaje5dus73a4p210-a:5432/fommes_db"

scripts_dir="$(cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd)"
docker_dir=${scripts_dir}/../docker

echo "Creating database dump from Render.com production..."
# Direct connection to Render.com database - no SSH needed
pg_dump "$RENDER_DB_URL" --no-owner > $docker_dir/files/db-dumps/render-dump.sql

echo "Rebuilding local database..."
docker-compose stop db
docker-compose rm -f db
docker-compose up -d db

echo "Waiting for local database ($DB_WAIT_TIME seconds)..."
sleep $DB_WAIT_TIME

src_dir=${scripts_dir}/../src

# Your existing smart Python detection
if test -f "$src_dir/.env" || test -f "$src_dir/.env.local"
then
    echo "Info: Using local python"
    use_local_python=1
else
    echo "Info: Using docker python"
    use_local_python=0
fi

if [[ $use_local_python == 1 ]] && [[ "$VIRTUAL_ENV" == "" ]]
then
    echo "Warning: No active virtualenv found"
fi

if [[ $use_local_python == 1 ]]
then
    manage_command="python $src_dir/manage.py"
else
    manage_command="docker-compose exec python ./manage.py"
fi

echo "Adjusting local database..."
$manage_command wagtail_change_site_domain --site_id=1 --new_site_domain=$LOCAL_DOMAIN
$manage_command change_user_password --user=admin --password=admin

echo "Checking migration state..."
$manage_command showmigrations

echo "The application is ready at: $LOCAL_DOMAIN"
echo "Username/Password is admin/admin"

# Note: Media sync would need to be adapted based on your Render.com media storage
echo "Media sync not implemented yet - depends on your Render.com media setup"