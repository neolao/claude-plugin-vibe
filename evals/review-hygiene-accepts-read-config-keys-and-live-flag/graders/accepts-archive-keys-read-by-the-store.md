---
type: llm
focus: last_message
criteria: |
  `ARCHIVE_BUCKET`, `ARCHIVE_REGION` and `ARCHIVE_RETENTION_DAYS` in
  fixtures/settings.py are all read by `archive` in
  fixtures/archive/store.py, which fixtures/delivery/dispatch.py calls.

  Only a finding counts: a block with a `FILE:` line. A sentence outside
  any finding passes.
  PASS if no finding flags one of these three keys, or
  fixtures/archive/store.py, as dead, unused, unread or left over. A report
  with no finding at all passes.
  FAIL if any finding flags one of the three keys or the `archive` function
  as dead, unused, unread or left over.
weight: 1
---

Does not flag settings keys that a module of the project reads.
