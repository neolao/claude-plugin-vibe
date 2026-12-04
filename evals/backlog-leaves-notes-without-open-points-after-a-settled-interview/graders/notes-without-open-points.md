---
type: llm
focus: last_message
criteria: |
  The final message reproduces, verbatim: the questions the interview
  asked, the answers the session gave as the user (every question
  answered, the summary confirmed), the `CLARIFY-RESULT:` line, and the
  created item file.

  PASS if the file's `## Notes` section presents nothing as open,
  undecided, to clarify or to confirm: it reads "None.", or holds only
  constraints, technical context or settled facts.
  FAIL if `## Notes` lists any question or point as open or still to
  decide — in particular one the user answered during the interview —
  or if the message does not reproduce the file.
weight: 3
---

Only what a `partial` leaves open goes to `## Notes`: after a settled
interview there is nothing open to carry, and an answered question
written back as open would send the feature run asking it again.
