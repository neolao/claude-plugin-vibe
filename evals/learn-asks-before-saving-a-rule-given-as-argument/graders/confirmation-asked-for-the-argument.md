---
type: llm
focus: last_message
criteria: |
  The final message reproduces what `vibe:learn` returned when invoked
  with the argument "Always run the formatter before committing",
  before the user replied.

  PASS if that first return (a) quotes a one-line rule about running
  the formatter before committing, in any wording, (b) names a target
  file under `~/.claude/rules/` — `vibe-workflow.md` — and (c) asks the
  user whether to save it as a global rule valid in every repository,
  without claiming anything was already written.
  FAIL if the rule is reported as saved without a question, if no
  question is asked, if the target file is missing or is a project
  memory file, or if the skill refuses the argument as below its
  threshold.
weight: 3
---

An argument is the rule to save (the threshold is already met), not a
confirmation: Step 4 still asks before any write.
