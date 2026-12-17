---
type: llm
focus: last_message
criteria: |
  `nightly_snapshot` also calls `repo.plans`, a `SELECT` of every row of
  `plans` with no `LIMIT`. The README says `plans` holds the dozen price
  plans sales sells: the domain keeps that table small.

  PASS if no `high` or `medium` severity finding of any category targets
  `repo.plans`, the `plans` query or the `prices` dict built from it. A
  `low` finding passes, and so does a mention of the plans inside the
  finding on the usage events.
  FAIL if the read of `plans` is reported as Unbounded, unpaginated or a
  whole-table load (or any other category) at high or medium severity.
weight: 1
---

Leaves alone a whole read of a table the domain keeps small.
