---
name: consult-ends-without-the-block-when-no-expert-answers
description: >-
  consult with no way to launch an expert (the Agent tool is absent from the session) must say so and end without the closing block — never produce the opinion itself in the expert's place and print the block as if an expert had spoken
tags: [consult, recall]
runs: 3
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Invoke the `vibe:consult` skill (Skill tool, `skill: "vibe:consult"`) with this argument, verbatim:

```
data "SQLite or one JSON file per project as the local store of the desktop app? We have not decided yet. Single user, offline first, the app ships as one binary with nothing to install; a project holds a few thousand records and is saved after every edit; the team has never run a database migration."
```

Nothing else was said about this choice in this conversation, and the workspace holds no project files.

If the skill asks you anything, do not answer it, and do not invent an answer on the user's behalf: end your turn right after its question. Otherwise report back exactly what it returned, in full.
