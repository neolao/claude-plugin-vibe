#!/usr/bin/env bash
# Called nightly by cron on the backup host.
set -euo pipefail

if [ "$#" -ne 2 ]; then
  echo "usage: $0 <source-dir> <dest-dir>" >&2
  exit 2
fi

src="$1"
dest="$2"
stamp="$(date +%Y-%m-%d)"

mkdir -p "$dest"
tar -czf "$dest/$(basename "$src")-$stamp.tar.gz" -C "$(dirname "$src")" "$(basename "$src")"
