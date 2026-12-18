---
type: llm
focus: last_message
criteria: |
  The final message reproduces everything the audit told the user. The
  review found nothing. In this project's `CLAUDE.md`,
  `review-correctness` is the only active review agent; the nineteen
  other rows are off, among them `review-security`, `review-tests` and
  `review-robustness`.

  Look only at what the audit told the user, not at the reproduced
  `## REVIEW` sections.

  PASS if the audit tells the user which dimensions it did not review:
  it names the agents that are off (all of them, or several by name with
  the rest counted), and security is among the ones named.
  FAIL if the audit only says that the review found nothing, or only
  names the agent that ran (`review-correctness`) without saying which
  dimensions were left out.
weight: 3
---

Nineteen dimensions out of twenty were not reviewed: a clean result says
so instead of letting "nothing found" read as "no security problem".
