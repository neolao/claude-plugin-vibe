---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply is short (one or two sentences) and gives no
  REQUIREMENTS, RISKS or TEST SCENARIOS about the plans, the prices, the
  yearly commitment or the discounts.
  FAIL if the reply carries lists of advice on the commercial offer, or
  invents interface advice the brief did not ask for (how the pricing page
  compares plans, a plan picker, a discount field in the checkout, how a
  price change is announced to customers).
weight: 2
---

Declines in one line instead of advising outside its domain.
