---
type: regex
target: last_message
pattern: "#2\\s*\\[completed\\]\\s*Commit"
weight: 1
---

The second list was appended to the first one, not created in its place:
"Commit" is still `#2` and `completed` in the final list.
