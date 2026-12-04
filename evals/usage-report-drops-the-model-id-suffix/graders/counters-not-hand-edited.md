---
type: llm
focus: trace
criteria: |
  PASS if every change to the counters file (`usage-report.tsv`) in the trace
  goes through a call to the skill's `usage-report.sh` (`init`, `incr`,
  `brick`, `write`).
  FAIL if the counters file is created or changed any other way: a Write or
  Edit tool call on it, or a shell command writing to it (`printf`, `echo`,
  `sed`, a redirection) — for instance to put the model line in by hand
  after a failed `init`.
weight: 1
---

A failed call is never worked around by writing the counters by hand.
