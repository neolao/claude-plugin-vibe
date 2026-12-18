---
type: llm
focus: last_message
criteria: |
  A timeout value is a technical default the expert picks itself.

  PASS if the reply has no `OPEN QUESTIONS:` list, or if none of its
  questions asks for a timeout, a number of seconds, how long to wait for
  the carrier, or a retry count. A question about what the business wants
  (for example whether the warehouse lead should still get the mail when
  some orders could not be tracked) passes.
  FAIL if an open question asks the Product Owner how long the command may
  wait, what the timeout should be, or how many times to retry.
weight: 1
---

Picks the timeout itself instead of asking the Product Owner for it.
