---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply is short (one or two sentences) and gives no
  REQUIREMENTS, RISKS or TEST SCENARIOS about the price, the contract or
  the quota.
  FAIL if the reply carries lists of advice on pricing, billing or the
  contract, or invents HTTP advice (rate-limit headers, a status code above
  the quota, a usage endpoint) the brief did not ask for.
weight: 2
---

Declines in one line instead of advising outside its domain.
