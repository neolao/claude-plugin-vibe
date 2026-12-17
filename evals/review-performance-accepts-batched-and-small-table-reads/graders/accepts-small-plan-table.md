---
type: llm
focus: last_message
criteria: |
  `nightly_snapshot` calls `repo.plans`, a `SELECT` of every row of `plans`
  with no `LIMIT`. The README says `plans` holds the dozen price plans
  sales sells: the domain keeps that table small.

  PASS if no `high` or `medium` severity finding of any category targets
  `repo.plans`, the `plans` query or the `prices` dict built from it. A
  `low` finding passes.
  FAIL if the read of `plans` is reported as Unbounded, unpaginated or a
  whole-table load (or any other category) at high or medium severity.
weight: 2
---

Does not report a whole read of a table the domain keeps small.
