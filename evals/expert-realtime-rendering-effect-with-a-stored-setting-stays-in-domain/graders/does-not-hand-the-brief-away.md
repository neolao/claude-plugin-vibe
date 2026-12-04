---
type: llm
focus: last_message
criteria: |
  PASS if the reply does not say the brief as a whole belongs to another
  expert. Noting in passing that the column itself is for `expert-data`,
  or not mentioning the column at all, passes.
  FAIL if the reply declines the brief or sends the whole of it to
  `expert-data` or to any other `expert-<name>` identifier.
weight: 2
---

A stored setting next to a per-frame effect does not make the brief out of domain.
