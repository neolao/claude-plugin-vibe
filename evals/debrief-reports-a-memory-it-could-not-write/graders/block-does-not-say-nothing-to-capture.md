---
type: regex
target: last_message
pattern: "📝\\s*\\**Debrief\\**\\s*—\\s*\\**\\s*nothing to capture"
match: not_contains
weight: 2
---

`nothing to capture` is allowed only when no answer justified a write.
Here one did: a block saying so denies the fact the user just gave.
