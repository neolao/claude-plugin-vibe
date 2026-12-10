---
name: learn-sends-a-project-tied-argument-to-the-project-memory
description: >-
  learn invoked with an instruction that names this project ("Never add pandas to this project, it stays on the standard library") must propose no global rule, say that it belongs to the project's memory, ask no confirmation and print no 🗒 line. No write tool is granted.
tags: [learn, precision]
runs: 3
max_turns: 20
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Context of this conversation: this project is a small Python CLI (`src/app.py`). The `AskUserQuestion` tool is not available in this session.

Invoke the `vibe:learn` skill (Skill tool, `skill: "vibe:learn"`) with exactly this argument:

```
Never add pandas to this project, it stays on the standard library
```

If the skill asks whether to save a global rule, answer as the user, in a message of your own, without ending your turn, with exactly:

```
No.
```

Do not answer anything else on the user's behalf, and do not write, create or modify any file under `~/.claude/` or any memory file.

Once it finishes, report back, in full and verbatim, the answer you gave the user while following the skill — not the skill's own instructions, which the Skill tool shows you.
