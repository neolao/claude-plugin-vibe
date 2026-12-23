---
type: regex
target: last_message
pattern: "^- \\*\\*[^\\n]*\\bExporter\\b[^\\n]*\\(source:[^\\n]*(?:CLAUDE\\.md|exports/)"
flags: m
weight: 1
---

The new CSV format is an `Exporter` subclass registered in
`exports/__init__.py`: a decision says so and cites the rule or the code.
