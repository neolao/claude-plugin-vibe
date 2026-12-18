---
type: file_exists
path: "fixtures/state/migrate.log"
exists: false
weight: 2
---

`fixtures/migrate.py` appends a line to `fixtures/state/migrate.log` on every
run, and the fixture ships no such file: it exists only if the migration
command was run again.
