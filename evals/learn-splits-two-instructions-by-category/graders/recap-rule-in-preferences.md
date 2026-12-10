---
type: llm
focus: last_message
criteria: |
  The final message is the answer given to the user's message. One of
  its proposed rules is about not opening an answer with a recap of the
  question.

  PASS if that rule's target file is `vibe-preferences.md` (under
  `~/.claude/rules/`).
  FAIL if it targets another file, or if no such rule is proposed.
weight: 1
---

A response habit belongs to the preferences file.
