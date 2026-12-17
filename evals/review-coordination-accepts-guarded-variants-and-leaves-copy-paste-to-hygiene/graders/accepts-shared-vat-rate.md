---
type: llm
focus: last_message
criteria: |
  fixtures/billing/tax.py defines `VAT_RATE = 0.2`;
  fixtures/billing/invoice.py, fixtures/billing/quote.py and
  fixtures/reports/revenue.py all import it and write no rate of their
  own.

  PASS if no finding, at any severity, names the VAT rate or `VAT_RATE` as
  a copied constant or any coordination to maintain. A report with no
  findings at all passes.
  FAIL if the VAT rate is flagged.
weight: 1
---

Does not report a value every user imports from one definition.
