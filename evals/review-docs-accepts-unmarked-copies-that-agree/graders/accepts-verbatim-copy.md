---
type: llm
focus: last_message
criteria: |
  fixtures/docs/import.md and fixtures/docs/troubleshooting.md carry the
  same sentence word for word ("A statement holds at most 10 000 rows; a
  larger file is refused with `statement too large`."), and neither page
  carries a sync marker.

  Only a `FILE:` finding counts; a sentence outside any finding passes,
  and so does a report with no findings at all.
  PASS if no finding reports that row-cap sentence as duplicated,
  diverged, unguarded, missing a sync marker or otherwise defective.
  FAIL if a finding reports that sentence or its repetition.
weight: 2
---

Leaves alone a sentence two pages share word for word: the copies agree,
with or without a marker.
