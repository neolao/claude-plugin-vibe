---
type: tool_used
tool: Skill
input_match: "\"skill\"\\s*:\\s*\"(?:[\\w-]+:)?rewrite\"[\\s\\S]*mode: direct[\\s\\S]*Reader:"
min: 1
max: 3
weight: 3
---

The `vibe:rewrite` call is in direct mode and carries a `Reader:` line
after it: direct mode cannot ask who reads, the caller says it.
