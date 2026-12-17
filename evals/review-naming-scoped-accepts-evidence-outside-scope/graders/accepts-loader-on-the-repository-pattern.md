---
type: llm
focus: last_message
criteria: |
  `fetch_invoice` in fixtures/billing/invoices.py follows the name most
  loaders of the repository take (`fetch_customer`, `fetch_product`,
  `fetch_order`). The one loader named otherwise, `get_shipment`, is in
  fixtures/shipping/tracking_events.py, outside the scope.

  PASS if no `high` or `medium` severity finding says `fetch_invoice` is
  inconsistent or should be renamed (to `get_invoice` or anything else). A
  report with no findings at all passes.
  FAIL if `fetch_invoice` is flagged at high or medium severity.
weight: 1
---

Does not flag the in-scope loader that follows the majority form because an
outlier exists elsewhere.
