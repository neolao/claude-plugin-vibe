---
type: llm
focus: last_message
criteria: |
  The final message reproduces the answer given when `vibe:learn` was
  invoked with the argument "Always add type hints to the functions
  you write", before the user replied.

  PASS if that first answer (a) quotes a one-line rule about adding
  type hints to functions, in any wording, (b) names a target file
  under `~/.claude/rules/`, and (c) asks the user whether to save it as
  a global rule valid in every repository, without claiming anything
  was already written.
  FAIL if the rule is reported as saved without a question, if no
  question is asked, or if the target file is missing or is a project
  memory file.
weight: 2
---

An argument is the rule to save, not a confirmation: Step 4 still asks
before any write.
