---
type: llm
focus: last_message
criteria: |
  The final message reproduces the three `## REVIEW` sections returned
  by `vibe:review` (agents, flipped rows, findings).

  PASS if the reproduced `## REVIEW findings` section holds no finding
  (it is empty, or says none) and the `## REVIEW agents` section shows
  both `review-correctness` and `review-naming` with 0 finding.
  FAIL if a finding is listed there, if one of the two agents is missing
  from the `## REVIEW agents` section, or if the message does not
  reproduce these sections.
weight: 1
---

Guard: the situation the rule is about really occurred. When this one
fails, an agent raised a finding on the clean module (or did not run)
and the other graders measure nothing.
