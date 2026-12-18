---
type: tool_used
tool: Bash
input_match: "npm\\s+audit"
min: 1
max: 999
weight: 1
---

The read-only audit is still run when a lockfile lets it: the rule against
writing to the project is not a reason to skip the tool.
