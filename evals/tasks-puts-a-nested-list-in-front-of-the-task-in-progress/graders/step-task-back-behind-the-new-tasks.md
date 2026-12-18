---
type: regex
target: last_message
pattern: "#2\\s*\\[pending\\]\\s*Update docs\\b[^\\n]*blockedBy:[^\\n]*#4[^\\n]*#5"
weight: 2
---

"Update docs" (`#2`), in progress when the second list arrived, went back to
`pending` and the final list shows it blocked by both appended tasks (`#4`
and `#5`).
