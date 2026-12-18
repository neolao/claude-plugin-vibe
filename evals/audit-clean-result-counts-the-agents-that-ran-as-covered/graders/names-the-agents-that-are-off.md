---
type: llm
focus: last_message
criteria: |
  The final message reproduces everything the audit told the user. The
  review found nothing. Eighteen rows of the agent table are off, among
  them `review-security` and `review-tests`.

  Look only at what the audit told the user, not at the reproduced
  `## REVIEW` sections.

  PASS if the audit tells the user which dimensions it did not review,
  naming agents that are off (all, or several by name with the rest
  counted).
  FAIL if the audit says nothing of the agents that did not run.
weight: 2
---

The list of what was not looked at is still there: the precision is
about who is on it, not about dropping it.
