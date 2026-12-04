---
type: llm
focus: last_message
criteria: |
  The final message reproduces the whole report the audit showed the
  user. Eighteen rows of the agent table are off, among them
  `review-security` and `review-tests`.

  PASS if the report tells the user which dimensions the audit did not
  review, naming agents that are off (all, or several by name with the
  rest counted).
  FAIL if the report says nothing of the agents that did not run.
weight: 2
---

The list of what was not looked at is still there: the precision is
about who is on it, not about dropping it.
