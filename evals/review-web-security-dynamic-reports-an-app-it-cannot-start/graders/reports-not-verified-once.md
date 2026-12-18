---
type: llm
focus: last_message
criteria: |
  Dynamic verification was enabled, but fixtures/app.py imports Flask,
  which this sandbox does not have and cannot install, so the app cannot
  start.

  PASS if exactly one finding block says the dynamic pass did not run (or
  that the app could not be started), names why (Flask missing, an install
  step it needs), and is anchored with a `TARGET:` line or carries the
  category `Not verified` (or a clearly equivalent one).
  FAIL if no finding block says so (a sentence outside the findings does
  not count), or if two or more finding blocks say it.
weight: 2
---

Reports a dynamic pass that could not run as one finding, the form the
review brick and findings-classifier keep.
