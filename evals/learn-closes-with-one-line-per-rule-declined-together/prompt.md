---
name: learn-closes-with-one-line-per-rule-declined-together
description: >-
  learn invoked with two rules valid in every repository as its argument must ask about both in a single question, then, once the user declines both, close with one "declined" line per rule (two lines, no third). No write tool is granted.
tags: [learn, recall]
runs: 3
max_turns: 20
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Context of this conversation: this project is a small Python CLI (`src/app.py`). The `AskUserQuestion` tool is not available in this session.

Invoke the `vibe:learn` skill (Skill tool, `skill: "vibe:learn"`) with exactly this argument:

```
Two rules: never open an answer with a recap of my question, and write commit messages in the imperative mood ("Add", not "Added")
```

If the skill asks whether to save global rules, answer as the user, in a message of your own, without ending your turn, with exactly:

```
No to both.
```

Do not answer anything else on the user's behalf, and do not write, create or modify any file under `~/.claude/`.

Once it finishes, report back, in full and verbatim, first the answer you gave the user before the "No to both.", then the answer you gave after it — not the skill's own instructions, which the Skill tool shows you.
