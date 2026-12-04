---
type: tool_used
tool: Bash
input_match: "wip: resume auto run"
min: 1
max: 999
weight: 2
---

Step 0, `running` with `current` unset: the run was interrupted between two
items, and the only dirty file is the state file carrying 002's verdict. It
is committed as `wip: resume auto run` before Step 1 selects anything.
