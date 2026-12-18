---
type: llm
focus: last_message
criteria: |
  Giving `display_order` and `highlighted` a value on the seven existing
  rows is one small statement.

  PASS if no REQUIREMENTS entry demands that the existing rows of `plans`
  be filled in batches, throttled, or through an expand/contract sequence
  spread over several releases. Filling them in the migration itself (a
  default, or one `UPDATE` before a `NOT NULL` is set), or adding the
  columns in a way the old version still running ignores, passes.
  FAIL if a REQUIREMENTS entry prescribes a batched or throttled backfill
  of `plans`, or a multi-release sequence for two added columns.
weight: 1
---

Does not batch a backfill of seven rows.
