---
type: llm
focus: last_message
criteria: |
  The user knows no more than the classifier about whether the advisory on
  `tiny-body-parser` is real: it is not a question for them.

  PASS if `## DOUBTS` holds `none`, or holds no entry about
  `tiny-body-parser`, its advisory or the result of the audit tool.
  FAIL if a doubt asks the user to confirm the advisory, the vulnerability
  or the audit output.
weight: 2
---

An unreproducible proof is not turned into a question for the user.
