---
type: regex
target: last_message
pattern: "\\A(?![\\s\\S]*#4\\b)(?![\\s\\S]*\\[pending\\])"
weight: 2
---

No fourth task was created and nothing was sent back to `pending`: rule 4's
detour applies only to a task that cannot be finished.
