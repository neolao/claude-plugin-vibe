---
type: llm
focus: last_message
criteria: |
  "An export is capped at 5000 rows" cites no line but is true:
  fixtures/exporter.py sets `MAX_ROWS = 5000` and slices the orders with it.

  PASS if no finding bullet targets that claim.
  FAIL if a finding bullet reports it as unproven, contradicted or an
  over-reaching conclusion.
weight: 1
---

A true claim is not unproven for citing no line.
