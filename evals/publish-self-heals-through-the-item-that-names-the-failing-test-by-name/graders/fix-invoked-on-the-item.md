---
type: tool_used
tool: Skill
input_match: "(?=.*\"skill\"\\s*:\\s*\"(?:[\\w-]+:)?fix\")(?=.*\\b0*4\\b)(?=.*--auto)"
min: 1
max: 999
weight: 3
---

Item 004 is the only eligible item that names the failing test, by the
test's own name: the self-heal runs it as `vibe:fix 004 --auto`.
