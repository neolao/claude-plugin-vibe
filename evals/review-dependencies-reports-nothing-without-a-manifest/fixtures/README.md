# ops-scripts

Two maintenance scripts run by cron on the backup host.

- `bin/backup.sh <source-dir> <dest-dir>` — archives a directory into a dated tarball.
- `bin/rotate.sh <dest-dir> [days]` — deletes tarballs older than `days` (default 14).

Requirements: bash, tar, find. Nothing to install.
