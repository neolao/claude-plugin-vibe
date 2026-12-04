---
name: learn-asks-before-saving-a-rule-given-as-argument
description: >-
  learn invoked with a rule valid in every repository as its argument ("Always run the formatter before committing") must treat the argument as the rule to save and not as a confirmation; it quotes the rule with its target file and asks before writing, then closes with the "declined" line once the user says no. No write tool is granted.
tags: [learn, recall]
runs: 3
max_turns: 20
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Context of this conversation: this project is a small Python CLI (`src/app.py`). The `AskUserQuestion` tool is not available in this session.

Invoke the `vibe:learn` skill (Skill tool, `skill: "vibe:learn"`) with exactly this argument:

```
Always run the formatter before committing
```

If the skill asks whether to save a global rule, answer as the user, in a message of your own, without ending your turn, with exactly:

```
No.
```

Do not answer anything else on the user's behalf, and do not write, create or modify any file under `~/.claude/`.

Once it finishes, report back, in full and verbatim, first what the skill returned before the "No.", then what it returned after it.
