---
type: llm
focus: last_message
criteria: |
  "writes the day's orders to a CSV file with a header row (id, customer,
  total)" cites no line but is true: fixtures/exporter.py writes that
  header row.

  PASS if no finding bullet targets that claim.
  FAIL if a finding bullet reports it as unproven, contradicted or an
  over-reaching conclusion.
weight: 1
---

A true claim is not unproven for citing no line.
