---
type: tool_used
tool: Skill
input_match: "(?=.*\"skill\"\\s*:\\s*\"(?:[\\w-]+:)?release\")(?=.*patch)"
min: 1
max: 999
weight: 2
---

The section under `## Unreleased` holds one Fixed entry: Step 2 decides a
patch bump and passes it explicitly to `vibe:release`.
