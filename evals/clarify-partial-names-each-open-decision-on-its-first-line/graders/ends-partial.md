---
type: regex
target: last_message
pattern: "CLARIFY-RESULT:\\s*partial\\s*—\\s*\\S"
match: contains
weight: 2
---

One decision settled, the others left open: the result is `partial`, with
its open points after the dash — not `settled`, not `abandoned`.
