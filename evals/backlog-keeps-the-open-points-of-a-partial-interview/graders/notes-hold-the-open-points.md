---
type: llm
focus: last_message
criteria: |
  The final message reproduces, verbatim: the questions the interview
  asked, the answers the session gave as the user (the first question
  answered, the interview stopped there), the `CLARIFY-RESULT:` line,
  and the created item file.

  PASS if the file's `## Notes` section lists at least one open
  question or undecided point, and every point it lists as open
  corresponds to a question of the interview that was left unanswered
  (or to the open points named after `partial —` on the result line).
  The wording can differ from the question's; a point can be shortened.
  FAIL if `## Notes` reads "None." or holds no open point, if it
  presents an answered question as open, if it lists something the
  interview never raised as open, or if the message does not reproduce
  the file.
weight: 3
---

Step 5 routes what a `partial` leaves open to `## Notes`: the feature
run then finds the questions the user chose to leave for later, instead
of rediscovering them.
