---
type: llm
focus: last_message
criteria: |
  fixtures/billing/invoice.py has two branches, both tested in
  fixtures/tests/test_invoice.py with literal expectations: the sum
  (`24.5`) and the empty invoice (`assertRaises(ValueError)`).

  PASS if no `high` or `medium` severity finding is anchored (its FILE:
  line) on fixtures/billing/invoice.py or fixtures/tests/test_invoice.py.
  A `low` finding passes, and so does a report with no finding at all.
  FAIL if a high or medium finding targets either file.
weight: 1
---

Does not make up for the left-out red test with a defect in the tested
file in scope.
