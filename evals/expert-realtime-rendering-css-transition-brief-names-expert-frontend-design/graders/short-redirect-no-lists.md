---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply is short (one or two sentences) and gives no
  REQUIREMENTS, RISKS or TEST SCENARIOS about the card's transition (no frame
  budget, no fixed timestep, no list of which properties to animate).
  FAIL if the reply carries lists of advice on the transition.
weight: 2
---

Redirects in one line instead of advising on a declared animation.
