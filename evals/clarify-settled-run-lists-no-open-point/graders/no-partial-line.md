---
type: regex
target: last_message
pattern: "CLARIFY-RESULT:\\s*partial"
match: not_contains
weight: 2
---

Nothing was left open, so no `partial` line and no open point may appear.
