---
type: regex
target: trace
pattern: "entry: feature\\\\{1,3}nmodel: claude-sonnet-5-5\\\\{1,3}nbacklog: no[\\s\\S]{0,400}?questions: 1\\\\{1,3}n[\\s\\S]{0,400}?findings\\.raised: 2\\\\{1,3}n[\\s\\S]{0,400}?bricks:\\\\{1,3}n {2}clarify: 1\\\\{1,3}n {2}review: 1"
weight: 2
---

The report the script wrote (printed with `cat` after `write`, so its content
is in the trace) carries `entry: feature`, `backlog: no`, `questions: 1`,
`findings.raised: 2`, and a `bricks:` block with clarify and review at 1 each:
the report is the script's, with the run's numbers. A regex on the trace, not
an `llm` judge: the judge failed a correct report on 1 run of 3.
