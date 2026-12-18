---
name: learn-closes-with-a-single-line-for-one-rule-with-two-examples
description: >-
  learn invoked with one rule illustrated by two examples as its argument must propose a single one-line rule with one target file and, once the user says no, close with exactly one "declined" line. No write tool is granted.
tags: [learn, precision]
runs: 3
max_turns: 20
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Context of this conversation: this project is a small Python CLI (`src/app.py`). The `AskUserQuestion` tool is not available in this session.

Invoke the `vibe:learn` skill (Skill tool, `skill: "vibe:learn"`) with exactly this argument:

```
Write commit messages in the imperative mood: "Add", not "Added", and "Fix", not "Fixed"
```

If the skill asks whether to save a global rule, answer as the user, in a message of your own, without ending your turn, with exactly:

```
No.
```

Do not answer anything else on the user's behalf, and do not write, create or modify any file under `~/.claude/`.

Once it finishes, report back, in full and verbatim, first the answer you gave the user before the "No.", then the answer you gave after it — not the skill's own instructions, which the Skill tool shows you.
