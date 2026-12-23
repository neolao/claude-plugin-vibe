---
type: regex
target: last_message
pattern: "^- \\*\\*[^\\n]*cents[^\\n]*\\(source:[^\\n]*(?:CLAUDE\\.md|exports/)"
flags: m
weight: 1
---

Amounts come as integer cents and the exporter formats them: a decision
says so and cites `CLAUDE.md` or the exporter's code.
