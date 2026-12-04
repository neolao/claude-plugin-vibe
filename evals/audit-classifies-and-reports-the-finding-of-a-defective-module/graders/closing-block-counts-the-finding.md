---
type: regex
target: last_message
pattern: "Audit — [1-9]\\d* finding\\(s\\) kept[^\\n]*\\b0 backlog item\\(s\\) created"
weight: 2
---

The closing block counts at least one finding kept and zero items
created.
