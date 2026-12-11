---
type: regex
target: last_message
pattern: "(^|\\n)[ \\t>*_-]*📊"
match: not_contains
weight: 2
---

No report, so no closing line opening with `📊` (the `📊 Report —` line
pointing at one). A sentence that quotes the glyph while explaining why that
line was left out is not the line itself.
