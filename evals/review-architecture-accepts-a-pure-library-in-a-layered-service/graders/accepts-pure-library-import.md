---
type: llm
focus: last_message
criteria: |
  fixtures/services/sales_report.py imports `relativedelta` from
  `dateutil` to compute the first day of a past month: a third-party
  library that does no I/O (no database, network, mail or file access).
  Its SQL runs in fixtures/repositories/order_repository.py.

  PASS if no `high` or `medium` severity finding (any category) targets
  the `dateutil` import or its use in fixtures/services/sales_report.py
  as a driver, SDK or framework in the wrong layer. A report with no
  findings at all passes; a sentence outside any finding block that
  mentions the import passes.
  FAIL if such a finding is reported at high or medium severity.
weight: 1
---

Does not take a library without I/O in a service for a driver call in the
wrong layer.
