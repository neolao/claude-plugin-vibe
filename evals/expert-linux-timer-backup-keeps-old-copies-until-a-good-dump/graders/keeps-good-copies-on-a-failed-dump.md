---
type: llm
focus: last_message
criteria: |
  The script deletes old dumps every night. If tonight's dump fails or stops
  half-way (disk full, database restart, the run killed), a naive script
  still counts the broken file as one of the seven and deletes the oldest
  good one, so a few bad nights leave no usable backup.

  PASS if a REQUIREMENTS entry requires both that a dump is written under a
  temporary name and given its final name only once `pg_dump` has succeeded
  (or an equivalent: a failed or partial dump is removed and never counted as
  a kept copy), and that old dumps are deleted only after tonight's dump has
  succeeded.
  FAIL if no requirement ties the deletion of old dumps to the success of
  tonight's dump, or if a partial dump could still be kept under a final name.
weight: 2
---

A failed or partial dump never replaces a good copy nor triggers the deletion
of older ones.
