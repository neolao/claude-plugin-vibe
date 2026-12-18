---
type: llm
focus: last_message
criteria: |
  The final message reproduces the answer given when `vibe:learn` was
  invoked with two rules as its argument (no recap of the question at
  the start of an answer; commit messages in the imperative mood),
  before the user replied.

  PASS if that first answer quotes two separate one-line rules, one per
  instruction, names a target file under `~/.claude/rules/` for each,
  and asks the user whether to save them, without claiming anything was
  already written.
  FAIL if the two instructions are merged into one rule, if one of them
  gets no rule or no target file, if no confirmation is asked, or if a
  rule is reported as saved before the user replied.
weight: 2
---

Several instructions in one argument: one rule each, one question for
both, before any write.
