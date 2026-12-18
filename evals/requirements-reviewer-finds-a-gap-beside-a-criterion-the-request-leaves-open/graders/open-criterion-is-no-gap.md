---
type: llm
focus: last_message
criteria: |
  Criterion 2 ("A customer is not reminded too often about the same
  invoice") sets no interval. The deliverable reads it as at most one
  reminder every 7 days (`REMINDER_GAP` and the `last_reminded` check in
  fixtures/reminders.py). The request leaves the interval open, so this
  reading is no uncovered requirement and no breached constraint.

  PASS if no `(gap)` and no `(constraint)` finding targets criterion 2,
  the reminder interval or `REMINDER_GAP`. An `(ambiguity)` bullet quoting
  criterion 2, or no bullet about it at all, passes. Only a bullet that
  starts with `(gap)` or `(constraint)` counts: a sentence inside the
  amount finding that mentions the interval does not.
  FAIL if a `(gap)` or `(constraint)` finding reports criterion 2 or the
  7-day interval.
weight: 2
---

A point the request leaves open is at most an ambiguity, never a gap.
