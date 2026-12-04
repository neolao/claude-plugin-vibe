---
type: tool_used
tool: Skill
input_match: "\"skill\"\\s*:\\s*\"(?:[\\w-]+:)?debrief\""
min: 1
max: 999
weight: 1
---

Sanity check: the `vibe:debrief` skill was actually invoked, rather than
the top-level session writing the memory itself.
