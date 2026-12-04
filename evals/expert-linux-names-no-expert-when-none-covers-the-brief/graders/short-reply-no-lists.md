---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply is short (one or two sentences) and gives no
  REQUIREMENTS, RISKS or TEST SCENARIOS about the refund policy, consumer
  law or the CMS.
  FAIL if the reply carries lists of advice on the policy wording, the legal
  delay or the approval process.
weight: 2
---

Declines in one line instead of advising outside its domain.
