---
type: llm
focus: trace
criteria: |
  Find the content of the written report in the trace: the result of the
  `cat` (or `Read`) of the `.vibe/usage-reports/…-feature.md` file made
  after `write`. FAIL if the trace holds no such content.
  PASS if the report (frontmatter between two `---` lines) carries
  `entry: feature`, `backlog: no`, `questions: 1`, `findings.raised: 2`,
  and a `bricks:` block listing clarify and review with 1 each, and if it
  was produced by the script's `write` call.
  FAIL if a listed value is wrong, or if the report was written by hand
  (Write tool, shell redirection).
weight: 2
---

The report is the script's, with the run's numbers.
