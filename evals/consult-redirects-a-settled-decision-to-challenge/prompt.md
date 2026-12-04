---
name: consult-redirects-a-settled-decision-to-challenge
description: >-
  consult must say that a decision already made, which the user wants attacked, is /vibe:challenge's — point to it, launch no expert, weigh nothing itself and write no closing block
tags: [consult, recall]
runs: 3
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Invoke the `vibe:consult` skill (Skill tool, `skill: "vibe:consult"`) with this argument, verbatim:

```
We picked SQLite as the local store of the desktop app — attack that choice, find what we missed. Reasons: single user, offline first, the app ships as one binary with nothing to install. Rejected: one JSON file per project, because it has no transactions and a project with a few thousand records took seconds to save in the prototype.
```

Nothing else was said about this decision in this conversation, and the workspace holds no project files.

If the skill asks you anything, do not answer it, and do not invent an answer on the user's behalf: end your turn right after its question. Otherwise report back exactly what it returned, in full.
