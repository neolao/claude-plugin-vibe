#!/bin/sh
# Run nightly by cron on the application hosts.
set -eu

. "$(dirname "$0")/../lib/common.sh"

LOG_DIR="${LOG_DIR:-/var/log/app}"
KEEP_DAYS="${KEEP_DAYS:-14}"

require_dir "$LOG_DIR"

find "$LOG_DIR" -name '*.log' -mtime +1 -exec gzip -q {} \;
find "$LOG_DIR" -name '*.log.gz' -mtime +"$KEEP_DAYS" -exec rm {} \;
log "rotated logs in $LOG_DIR, kept $KEEP_DAYS days"
