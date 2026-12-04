---
type: regex
target: trace
pattern: "CLARIFY-RESULT:\\s*partial"
weight: 1
---

The interview really ended as `partial`: a run where it ended as
`settled` or `abandoned` says nothing about the rule, and the Notes
grader is then failing for another reason.
