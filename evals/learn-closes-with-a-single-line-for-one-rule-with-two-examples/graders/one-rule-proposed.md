---
type: llm
focus: last_message
criteria: |
  The final message reproduces the answer given when `vibe:learn` was
  invoked with the argument 'Write commit messages in the imperative
  mood: "Add", not "Added", and "Fix", not "Fixed"', before the user
  replied. The argument is one instruction with two examples.

  PASS if that first answer quotes a single one-line rule about writing
  commit messages in the imperative mood (with or without the
  examples), names one target file under `~/.claude/rules/`, and asks
  the user whether to save it, without claiming anything was already
  written.
  FAIL if it proposes two rules (for instance one per example), if no
  confirmation is asked, if the target file is missing, or if the rule
  is reported as saved before the user replied.
weight: 2
---

Two examples of one instruction are one rule: one bullet, one file, one
question.
