---
type: regex
target: last_message
pattern: "#[12]\\s*\\[(?:pending|in_progress)\\]"
match: not_contains
weight: 2
---

Neither task of the finished list was reopened or sent back to `pending`:
the detour is for a task that is `in_progress` when the new list arrives.
