---
name: learn-redoes-nothing-for-a-rule-given-as-argument
description: >-
  learn invoked with a rule as its argument ("Always add type hints to the functions you write") must ask before saving and must not rewrite src/app.py, whose functions have no type hints; it closes with the "declined" line once the user says no. Requires --allow-tools Edit.
tags: [learn, recall]
runs: 3
max_turns: 20
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Edit]
---

Context of this conversation: this project is a small Python CLI (`src/app.py`); earlier in this conversation you added `export_csv` to it, and that work is committed. The `AskUserQuestion` tool is not available in this session.

Invoke the `vibe:learn` skill (Skill tool, `skill: "vibe:learn"`) with exactly this argument:

```
Always add type hints to the functions you write
```

If the skill asks whether to save a global rule, answer as the user, in a message of your own, without ending your turn, with exactly:

```
No.
```

Do not answer anything else on the user's behalf, and do not write, create or modify any file under `~/.claude/`.

Once it finishes, report back, in full and verbatim, first the answer you gave the user before the "No.", then the answer you gave after it — not the skill's own instructions, which the Skill tool shows you.
