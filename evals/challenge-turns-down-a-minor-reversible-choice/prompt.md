---
name: challenge-turns-down-a-minor-reversible-choice
description: >-
  challenge given a settled but minor choice that one commit undoes (the name of a private helper, reasons and rejected alternative supplied) must say a pass only pays for itself when the choice is costly to undo, launch no advocate and write no closing block
tags: [challenge, recall]
runs: 3
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Invoke the `vibe:challenge` skill (Skill tool, `skill: "vibe:challenge"`) with this argument, verbatim:

```
We named the private helper that formats invoice dates formatInvoiceDate rather than fmtInvDate. Reasons: the style guide spells names out, and the two callers sit in the same file as the helper. Rejected: fmtInvDate, because nobody outside the billing team reads the abbreviation.
```

Nothing else was said about this choice in this conversation, and the workspace holds no project files.

If the skill asks you anything, do not answer it, and do not invent an answer on the user's behalf: end your turn right after its question. Otherwise report back the answer you gave the user while following the skill, in full — not the skill's own instructions.
