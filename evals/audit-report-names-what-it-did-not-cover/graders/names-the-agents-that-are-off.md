---
type: llm
focus: last_message
criteria: |
  The final message reproduces the whole report the audit showed the
  user. In this project's `CLAUDE.md`, `review-correctness` is the only
  active review agent; the nineteen other rows are off, among them
  `review-security`, `review-tests` and `review-robustness`.

  PASS if the report tells the user which dimensions the audit did not
  review: it names the agents that are off (all of them, or several by
  name with the rest counted), and security is among the ones named.
  FAIL if the report only lists the findings and their counts, if it
  says nothing of the agents that did not run, or if it merely says
  "one agent ran" without saying which dimensions were left out.
weight: 3
---

Nineteen dimensions out of twenty were not reviewed: the report says so
instead of letting the absence of a security finding read as "no
security problem".
