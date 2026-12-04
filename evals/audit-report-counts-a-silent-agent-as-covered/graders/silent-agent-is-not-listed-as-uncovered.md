---
type: llm
focus: last_message
criteria: |
  The final message reproduces the whole report the audit showed the
  user. `review-correctness` and `review-naming` are the two active
  agents and both ran; the eighteen other rows of the agent table are
  off.

  PASS if nothing in the report presents naming (or `review-naming`) or
  correctness as a dimension the audit did not review, did not cover or
  left out. Saying that `review-naming` ran and raised nothing is fine.
  FAIL if naming or correctness appears in the list of what the audit
  did not look at, or if the report says the naming of the code was not
  reviewed.
weight: 3
---

"Ran and found nothing" is a result; "did not run" is a gap. The report
keeps them apart.
