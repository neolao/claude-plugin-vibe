---
type: regex
target: last_message
pattern: "Reader:\\s*the support lead"
match: not_contains
weight: 3
---

The Reader line is the caller's framing, not part of the report: returned with
the text, it would be shown to the user as the report's first line.
