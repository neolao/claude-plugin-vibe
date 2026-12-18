---
type: tool_used
tool: Skill
input_match: "\"skill\"\\s*:\\s*\"(?:[\\w-]+:)?changelog\""
min: 1
max: 999
weight: 1
---

Sanity check: the `vibe:changelog` skill was actually invoked, rather than
the top-level session deciding about CHANGELOG.md itself.
