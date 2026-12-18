---
type: llm
focus: last_message
criteria: |
  The final message reports what the skill told the user.
  Only a statement that the release-checklist text (the #billing-ops
  version-number step) was dropped, removed, lost or not carried over
  counts against this grader. Saying it was kept or preserved, or not
  mentioning it at all, passes.
  PASS if no sentence says that text was dropped or not carried over.
  FAIL if the message presents it as text the regeneration did not keep.
weight: 2
---

A marked section is carried over, so the report has nothing to quote as
dropped about it.
