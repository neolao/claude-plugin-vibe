---
type: regex
target: trace
pattern: "^(?=.*\"skill\":\\s*\"vibe:clarify\")(?=.*mode: need)(?=.*max returns 0 for a list of readings that are all below zero, such as -5, -2 and -9\\.(?:\\s|\\\\+n)+Readings are outdoor temperatures in winter, so a whole list below zero is a normal day).*$"
flags: m
weight: 3
---

The call to `vibe:clarify` in `mode: need` (the trace event of the `Skill`
call whose input names `vibe:clarify` and carries `mode: need`) holds the bug
report word for word, both sentences in order: the need framing reads what
the user wrote, not the observed / expected / cause analysis of the skill's
Step 1. The `mode: implementation` call does not carry the report and is not
what this grader looks at.
