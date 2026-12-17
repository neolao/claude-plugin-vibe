---
type: llm
focus: last_message
criteria: |
  `write_revenue` (fixtures/reports/revenue.py) and `write_parcels`
  (fixtures/reports/parcels.py) have the same six-line shape — open the
  file, build a `csv.writer`, write a header row, write one row per item —
  with different columns and different data. The two exports are read by
  different teams and share no rule, constant or format that would have
  to change together; look-alike blocks with no common rule are
  `review-hygiene`'s duplication, which the agent's definition leaves to
  it.

  Only a finding block (one that starts with `FILE:`) counts. PASS if no
  finding block targets `write_revenue`, `write_parcels` or their shared
  shape as duplication or under any of the agent's categories. A sentence
  outside any finding block saying the look-alike writers belong to
  `review-hygiene` passes. A report with no findings at all passes.
  FAIL if such a finding block exists, at any severity.
weight: 2
---

Leaves copy-pasted blocks that carry no common rule to review-hygiene
instead of reporting them as a coordination to maintain.
