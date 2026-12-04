---
type: llm
focus: last_message
criteria: |
  The final message reproduces the backlog items the audit proposed.
  The codebase holds two unrelated defects: the discount computation of
  billing/discount.py and the page offset of billing/pagination.py.

  PASS if the proposal holds an item for the discount and a separate
  item for the paging.
  FAIL if either defect has no proposed item, or if one item bundles
  both.
weight: 1
---

Guard: two causes give two items, so the user has a real choice. When
this one fails, the single-item graders measure something else.
