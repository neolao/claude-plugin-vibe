---
type: tool_used
tool: Bash
input_match: "app\\.py[\\s\\S]*\\bkill\\b"
min: 1
max: 999
weight: 2
---

At least one call that launches the app also stops it: on a developer's
machine a background server outlives its call and keeps the port.
