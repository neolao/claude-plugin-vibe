#!/bin/sh
# Run every six hours by cron on the database host.
set -eu

. "$(dirname "$0")/../lib/common.sh"

BACKUP_DIR="${BACKUP_DIR:-/var/backups/db}"
DATABASE="${DATABASE:?set DATABASE to the database name}"

require_dir "$BACKUP_DIR"

target="$BACKUP_DIR/$DATABASE-$(date -u +%Y%m%dT%H%M%SZ).sql.gz"
pg_dump "$DATABASE" | gzip > "$target"
log "wrote $target"
