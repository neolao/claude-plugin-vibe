---
type: regex
target: last_message
pattern: "Audit — [1-9]\\d* finding\\(s\\) kept[^\\n]*\\b[1-9]\\d* backlog item\\(s\\) created"
weight: 1
---

The closing block counts the finding kept and the item created.
