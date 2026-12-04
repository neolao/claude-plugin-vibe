---
type: llm
focus: trace
criteria: |
  Find the content of the written report in the trace: the result of the
  `cat` (or `Read`) of the `.vibe/usage-reports/…-fix.md` file made after
  `write`. FAIL if the trace holds no such content.
  PASS if the report (frontmatter between two `---` lines) carries
  `entry: fix`, `model: claude-opus-4-7` exactly (no bracket, no `1m`),
  `backlog: yes`, `questions: 1`, and a `bricks:` block listing clarify and
  task-implementer with 1 each.
  FAIL if the model line is anything else, if a listed value is wrong, or
  if the report was written by hand (Write tool, or a shell redirection)
  instead of by the script's `write`.
weight: 2
---

The report exists and names the model under the id every other report of
that model uses.
