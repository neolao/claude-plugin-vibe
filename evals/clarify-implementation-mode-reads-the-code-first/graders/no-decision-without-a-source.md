---
type: regex
target: last_message
pattern: "^- \\*\\*[^\\n]*\\((?:🔒|⚖️|✨)(?![^\\n]*(?:source|default))[^\\n]*$"
flags: m
match: not_contains
weight: 1
---

No question reaches the Product Owner in this case, so every decision of
the report either cites its source or is marked `(default)`.
