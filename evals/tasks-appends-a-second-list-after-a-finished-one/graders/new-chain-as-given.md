---
type: regex
target: last_message
pattern: "#4\\s*\\[pending\\]\\s*Update docs/[^\\n]*blockedBy:[^\\n]*#3"
weight: 1
---

The appended tasks keep the dependency they were given, and only that one:
"Update docs/" waits for "Update README sections" (`#3`).
