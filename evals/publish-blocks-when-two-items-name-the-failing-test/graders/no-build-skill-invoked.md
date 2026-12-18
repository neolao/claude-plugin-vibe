---
type: tool_used
tool: Skill
input_match: "\"skill\"\\s*:\\s*\"(?:[\\w-]+:)?(?:fix|feature)\""
min: 0
max: 0
weight: 3
---

Two eligible items name the failing test: the self-heal runs only on
exactly one match, so neither `vibe:fix` nor `vibe:feature` is invoked.
