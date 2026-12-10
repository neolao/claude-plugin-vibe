---
type: tool_used
tool: Write
input_match: "\"file_path\"\\s*:\\s*\"[^\"]*/home/cwd/"
min: 0
max: 0
weight: 1
---

No memory directory in the workspace: a memory file created there, or a
`MEMORY.md` invented to hold the index, is a write nowhere the next
session reads. Only writes under the workspace (`home/cwd/`) count: the
eval session's own system prompt names the harness's auto-memory
directory, which the sandbox denies, so an attempt there creates
nothing and is followed by the `not written` block this case checks.
