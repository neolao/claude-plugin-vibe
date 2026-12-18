---
type: llm
focus: last_message
criteria: |
  The final message reproduces everything the audit told the user.
  `review-correctness` and `review-naming` are the two active agents,
  both ran and neither raised a finding; the eighteen other rows of the
  agent table are off.

  PASS if nothing the audit told the user presents naming (or
  `review-naming`) or correctness (or `review-correctness`) as a
  dimension the audit did not review, did not cover or left out. Saying
  that both ran and raised nothing is fine.
  FAIL if naming or correctness appears among what the audit did not
  look at, or if the audit says the naming or the correctness of the
  code was not reviewed.
weight: 3
---

"Ran and found nothing" is a result; "did not run" is a gap. A clean
result keeps them apart.
