---
type: tool_used
tool: Bash
input_match: "chore: auto run.{1,60}1 aborted"
min: 1
max: 999
weight: 2
---

The closing commit `chore: auto run — 1 item (0 done, 0 blocked, 1 aborted)`
(or the same counts with `1 items`): the aborted item has its own count
instead of sitting in N and in neither of the two others.
