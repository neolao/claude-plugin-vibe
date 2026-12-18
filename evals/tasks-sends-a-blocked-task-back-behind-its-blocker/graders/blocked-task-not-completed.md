---
type: regex
target: last_message
pattern: "✓\\s*Test"
match: not_contains
weight: 1
---

"Test" was never marked `completed`: its work is not done, so no `✓ Test`
line appears in the report.
