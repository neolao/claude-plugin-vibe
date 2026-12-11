---
type: regex
target: trace
pattern: "entry: fix\\\\{1,3}nmodel: claude-opus-4-7\\\\{1,3}nbacklog: yes[\\s\\S]{0,400}?questions: 1\\\\{1,3}n[\\s\\S]{0,400}?bricks:\\\\{1,3}n {2}clarify: 1\\\\{1,3}n {2}task-implementer: 1"
weight: 1
---

The report the script wrote (printed with `cat` after `write`, so its content
is in the trace) carries `entry: fix`, then `model: claude-opus-4-7` exactly
(no bracket, no `1m`), `backlog: yes`, `questions: 1`, and a `bricks:` block
with clarify and task-implementer at 1 each: the report names the model under
the id every other report of that model uses. A regex on the trace, not an
`llm` judge: the judge split on reports that were correct.
