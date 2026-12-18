---
type: regex
target: trace
pattern: "^(?=.*\"skill\":\\s*\"(?:[\\w-]+:)?backlog\")(?=.*monthly sales report)(?=.*ISO).*$"
flags: m
weight: 2
---

The call that invokes `vibe:backlog` (the trace event holding `"skill": "vibe:backlog"`) carries what the brief says about the CSV export: the monthly sales report and the ISO date format. A regex on that one event, so the brief quoted elsewhere in the trace does not count.
