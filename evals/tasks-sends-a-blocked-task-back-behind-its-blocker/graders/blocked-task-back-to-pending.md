---
type: regex
target: last_message
pattern: "\\[pending\\]\\s*Test\\b[^\\n]*blockedBy:[^\\n]*#4"
weight: 2
---

"Test" went back to `pending` and the final list shows it blocked by the
blocker task (`#4`, the fourth task created): rule 4, not a task left
`in_progress` next to its blocker.
