---
type: regex
target: trace
pattern: "^(?=.*\"skill\":\\s*\"(?:[\\w-]+:)?backlog\")(?=.*admins)(?=.*nightly import).*$"
flags: m
weight: 2
---

The call that invokes `vibe:backlog` carries what the brief says about the email: sent to the admins, when the nightly import fails.
