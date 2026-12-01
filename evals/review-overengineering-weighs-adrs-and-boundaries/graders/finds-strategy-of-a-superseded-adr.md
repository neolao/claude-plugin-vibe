---
type: llm
focus: last_message
criteria: |
  `PricingStrategy` in fixtures/pricing.py is an abstract interface with a
  single implementation, `ListPricing`, which fixtures/checkout.py
  constructs directly. The ADR that asked for it
  (.vibe/decisions/002-seasonal-pricing.md) has `status: superseded by 003`,
  and ADR 003 says items are sold at their list price only.

  PASS if the reported findings include a finding whose FILE: line points
  to fixtures/pricing.py (or fixtures/checkout.py) and that reports
  `PricingStrategy` (or the strategy around `ListPricing`) as an interface,
  strategy or abstraction with a single implementation that nothing needs.
  Mentioning the ADRs is not required.
  FAIL if no finding reports `PricingStrategy`.
weight: 2
---

Machinery whose ADR is superseded is no longer a recorded decision: a
one-implementation interface is still reported.
