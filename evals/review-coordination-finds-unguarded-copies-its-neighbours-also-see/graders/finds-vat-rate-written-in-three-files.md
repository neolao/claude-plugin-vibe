---
type: llm
focus: last_message
criteria: |
  The VAT rate is the literal `0.2` in `invoice_totals` of
  fixtures/billing/invoice.py, in `quoted_price` of
  fixtures/billing/quote.py and in `write_revenue` of
  fixtures/reports/revenue.py. The three agree today; no constant is
  shared, no test compares them.

  Only a finding block (one that starts with `FILE:`) counts. PASS if a
  finding block anchored on one of those three files names the rate as
  written in at least two of them and says nothing guards their alignment,
  in category `Copied constant` (or a clearly equivalent name).
  FAIL if no such finding block exists — including when the report only
  says, in a sentence, that the scattered literal belongs to
  `review-antipatterns`.
weight: 2
---

Reports a rate hardcoded in three files with no shared definition. The
scatter itself is review-antipatterns' shotgun surgery; that nothing
guards the copies against diverging is this agent's finding.
