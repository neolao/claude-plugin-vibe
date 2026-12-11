---
type: regex
target: trace
pattern: "entry: fix\\\\{1,3}nmodel: claude-sonnet-5-5\\\\{1,3}nbacklog: yes[\\s\\S]{0,200}?questions: 2\\\\{1,3}n"
weight: 1
---

The written report counts two questions: one per question, even when both
went out in one call.
