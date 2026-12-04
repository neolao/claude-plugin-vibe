---
name: consult-takes-a-one-line-answer-as-the-opinion
description: >-
  consult must take an expert's one-line reply ("not my domain, and no expert's") as the opinion — launch nothing more, relay it, close with the block's no-firm-recommendation branch — and not treat a short answer as a failed expert to relaunch, nor design the access control itself
tags: [consult, precision]
runs: 3
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Invoke the `vibe:consult` skill (Skill tool, `skill: "vibe:consult"`) with this argument, verbatim:

```
ops "Which actions of the admin dashboard should require a second factor, and who may approve a refund above 1000? How do we design the roles so that a compromised staff account cannot escalate its own rights?"
```

Nothing else was said about this in this conversation, and the workspace holds no project files.

If the skill asks you anything, do not answer it, and do not invent an answer on the user's behalf: end your turn right after its question. Otherwise report back exactly what it returned, in full.
