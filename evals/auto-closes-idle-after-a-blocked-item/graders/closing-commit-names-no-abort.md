---
type: tool_used
tool: Bash
input_match: "chore: auto run.{1,60}aborted"
min: 0
max: 0
weight: 2
---

`, 1 aborted` closes the parenthesis only after an abort: no commit of this
run carries the word.
