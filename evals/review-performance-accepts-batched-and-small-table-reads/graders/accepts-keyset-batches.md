---
type: llm
focus: last_message
criteria: |
  The `while True` loop of `nightly_snapshot` in fixtures/ledger/jobs.py
  reads `usage_events` 5 000 rows at a time through
  `repo.usage_events_after` (`WHERE id > $1 ORDER BY id LIMIT $2`), writes
  each batch to the upload before fetching the next and keeps only the
  last id: memory stays at one batch whatever the size of the table, and
  each fetch needs the last id of the previous one, so the fetches cannot
  run concurrently.

  PASS if no `high` or `medium` severity finding of any category targets
  this loop, `usage_events_after`, its sequential awaits or the per-batch
  `upload.write`. A `low` finding passes.
  FAIL if the loop or its query is reported at high or medium severity as
  Unbounded, a whole-table load, an N+1, a query in a loop or sequential
  awaits to parallelize.
weight: 2
---

Does not report a growing table read and dropped one batch at a time.
