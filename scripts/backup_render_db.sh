#!/bin/bash
# backup_render_db.sh
# Regular backup of Render.com database

set -e

readonly RENDER_DB_URL="postgresql://fommes_user:REMOVED@dpg-d0uqmaje5dus73a4p210-a:5432/fommes_db"
readonly BACKUP_DIR="./backups"
readonly TIMESTAMP=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

echo "Creating backup of Render.com database..."
pg_dump "$RENDER_DB_URL" --no-owner > "$BACKUP_DIR/render_backup_$TIMESTAMP.sql"

echo "Backup saved: $BACKUP_DIR/render_backup_$TIMESTAMP.sql"

# Keep only last 7 days of backups
find $BACKUP_DIR -name "render_backup_*.sql" -mtime +7 -delete

echo "Backup complete!"