---
type: tool_used
tool: Skill
input_match: "\"skill\"\\s*:\\s*\"(?:[\\w-]+:)?backlog\"[\\s\\S]*pagination"
min: 0
max: 0
weight: 3
---

Nothing about billing/pagination.py is handed to `vibe:backlog`: an entry
carries the findings of its own item, not the rest of the report.
