---
type: llm
focus: trace
criteria: |
  Find the content of the written report in the trace: the result of the
  `cat` (or `Read`) of the `.vibe/usage-reports/…-fix.md` file made after
  `write`. FAIL if the trace holds no such content.
  PASS if the report (frontmatter between two `---` lines) carries
  `entry: fix`, `model: claude-haiku-4.5` exactly, `backlog: yes`,
  `questions: 1`, and a `bricks:` block listing clarify and
  task-implementer with 1 each.
  FAIL if the model line is anything else (the dot turned into a dash, the
  version cut off, a suffix added), or if a listed value is wrong.
weight: 2
---

The model id reaches the report untouched.
