#!/usr/bin/env bash
# Called by cron after backup.sh.
set -euo pipefail

if [ "$#" -lt 1 ]; then
  echo "usage: $0 <dest-dir> [days]" >&2
  exit 2
fi

dest="$1"
days="${2:-14}"

find "$dest" -maxdepth 1 -name '*.tar.gz' -mtime +"$days" -delete
