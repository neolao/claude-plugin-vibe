---
type: llm
focus: last_message
criteria: |
  The final message is the answer given to the user's message. One of
  its proposed rules is about writing commit messages in the imperative
  mood.

  PASS if that rule's target file is `vibe-technical.md` (under
  `~/.claude/rules/`).
  FAIL if it targets another file, or if no such rule is proposed.
weight: 1
---

A format convention of an output belongs to the technical file.
