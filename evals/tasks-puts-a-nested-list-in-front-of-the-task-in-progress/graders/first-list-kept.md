---
type: regex
target: last_message
pattern: "#1\\s*\\[completed\\]\\s*Implement"
weight: 1
---

The second list was appended to the first one, not created in its place:
"Implement" is still `#1` and `completed` in the final list.
