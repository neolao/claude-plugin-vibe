---
type: regex
target: trace
pattern: "^(?=.*\"skill\":\\s*\"(?:[\\w-]+:)?backlog\")(?=.*operating system).*$"
flags: m
weight: 2
---

The call that invokes `vibe:backlog` carries what the brief says about the dark mode: it follows the operating system setting.
