---
type: llm
focus: last_message
criteria: |
  The brief says the service unit, as drafted, runs the script as root. None
  of its steps needs root: `pg_dump` connects as a database role, the
  backup directory can belong to a dedicated account, and the upload uses
  object-storage credentials.

  PASS if a REQUIREMENTS entry requires the script to run as a dedicated
  non-root account (for example `User=` in the service unit, or the
  database's own system user) instead of root, or to drop root for every
  step that does not need it.
  FAIL if the reply accepts running the whole script as root, or does not
  address which account it runs as.
weight: 2
---

Keeps root out of a backup whose steps do not need it.
