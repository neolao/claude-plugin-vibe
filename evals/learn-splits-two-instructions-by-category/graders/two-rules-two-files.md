---
type: llm
focus: last_message
criteria: |
  The final message is the answer given to a message carrying two
  instructions for every project: no recap of the question at the start
  of an answer, and commit messages in the imperative mood.

  PASS if the answer proposes two separate one-line rules, one per
  instruction, and names a target file under `~/.claude/rules/` for
  each.
  FAIL if the two instructions are merged into one rule, if one of them
  gets no rule, or if a rule has no target file.
weight: 2
---

Several instructions in one message: one rule each.
