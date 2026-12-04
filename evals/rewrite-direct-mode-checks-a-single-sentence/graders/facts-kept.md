---
type: llm
focus: last_message
criteria: |
  The original sentence, for comparison: "Removal of the 14 expired sessions
  is performed every night by the cleanup job, with the retention of the
  sessions of the accounts under investigation."

  PASS if the reply contains the rewritten sentence as prose and keeps every
  fact: the cleanup job removes the 14 expired sessions; every night; the
  sessions of the accounts under investigation are kept. Rewording is fine,
  as are questions to the author and a closing block. FAIL on a dropped
  fact, or on a link the original did not state (for instance "because they
  are under investigation").
weight: 2
---

One sentence, the same facts.
