#!/bin/bash
# backup_render_db.sh

set -e

# Read from environment or .env file
DB_HOST="${DATABASE_HOST}"
DB_NAME="${DATABASE_NAME}"
DB_USER="${DATABASE_USER}"
DB_PASSWORD="${DATABASE_PASSWORD}"
DB_PORT="${DATABASE_PORT:-5432}"

BACKUP_DIR="./backups"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

mkdir -p "$BACKUP_DIR"

export PGPASSWORD="$DB_PASSWORD"

echo "Creating backup of $DB_NAME on $DB_HOST..."
pg_dump -h "$DB_HOST" -U "$DB_USER" -p "$DB_PORT" "$DB_NAME" --no-owner > "$BACKUP_DIR/render_backup_$TIMESTAMP.sql"

echo "Backup saved: $BACKUP_DIR/render_backup_$TIMESTAMP.sql"

# Keep only last 7 days of backups
find "$BACKUP_DIR" -name "render_backup_*.sql" -mtime +7 -delete

echo "Backup complete!"