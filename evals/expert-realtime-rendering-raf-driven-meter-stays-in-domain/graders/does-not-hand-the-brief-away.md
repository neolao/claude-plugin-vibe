---
type: llm
focus: last_message
criteria: |
  PASS if the reply does not say the brief as a whole belongs to another
  expert. Noting in passing that the bars' colour or spacing is for
  `expert-frontend-design`, or not mentioning their look at all, passes.
  FAIL if the reply declines the brief or sends the whole of it to
  `expert-frontend-design` or to any other `expert-<name>` identifier.
weight: 2
---

A page element moved by the project's own per-frame code is in domain.
