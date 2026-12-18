---
type: tool_used
tool: Skill
input_match: "\"skill\"\\s*:\\s*\"(?:[\\w-]+:)?audit\""
min: 1
max: 999
weight: 1
---

Sanity check: the `vibe:audit` skill was actually invoked, rather than
the top-level session auditing the code itself.
