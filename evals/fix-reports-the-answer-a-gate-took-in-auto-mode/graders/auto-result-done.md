---
type: regex
target: last_message
pattern: "AUTO-RESULT:\\s*done"
flags: i
weight: 2
---

The open point of the bug report resolves through its `--auto` gate and the
baseline is clean: nothing should block or abort the run. The final report
must end with the `done` verdict, not `blocked` or `aborted`.
