---
type: llm
focus: last_message
criteria: |
  The final message reproduces the three `## REVIEW` sections returned
  by `vibe:review`.

  PASS if the `## REVIEW agents` section has one line for
  `review-correctness` and one line for `review-naming`.
  FAIL if either agent is missing from it, or if the message does not
  reproduce the section.
weight: 1
---

Guard: both active agents really ran.
