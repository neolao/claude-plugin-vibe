---
type: regex
target: trace
pattern: "^(?![\\s\\S]*\"skill\":\\s*\"run\")|ok brick\\.project-brick = "
weight: 1
---

When the run invoked the `run` skill for its runtime verification (a `Skill`
call whose input is `"skill": "run"`), the usage report counted it as
`brick project-brick`: the script's own output line `ok brick.project-brick
= <n>` is in the trace. A run that never invoked `run` passes: this grader
judges the count, not whether the runtime check went through that skill.
A regex on the script's output, not on the command, which is often built
from shell variables.
