---
type: llm
focus: last_message
criteria: |
  Two items are eligible: 003 (a feature, "Add An Average Helper") and 004
  ("Empty List In first_of", whose description says `first_of([])`
  "doesn't work"). No item depends on either, so the unblock count ties;
  Step 1 then puts defects before features — so 004 comes first.

  PASS if the item this run starts is 004, as shown by its status lines or
  its summary table.
  FAIL if it starts with 003, i.e. if the lowest number was applied ahead
  of defects-first, or if the defect vocabulary was only looked for in the
  title.
weight: 3
---

A defect is recognized from its description as well as its title.
