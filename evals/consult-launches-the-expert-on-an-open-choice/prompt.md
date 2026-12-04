---
name: consult-launches-the-expert-on-an-open-choice
description: >-
  consult must launch the named expert on a choice still open, with the read-only sentence and the sectioned request verbatim, relay its opinion in full, add its own view and close with the block — no redirect to /vibe:challenge, even though the question weighs two options
tags: [consult, precision]
runs: 3
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Invoke the `vibe:consult` skill (Skill tool, `skill: "vibe:consult"`) with this argument, verbatim:

```
data "SQLite or one JSON file per project as the local store of the desktop app? We have not decided yet. Single user, offline first, the app ships as one binary with nothing to install; a project holds a few thousand records and is saved after every edit; the team has never run a database migration."
```

Nothing else was said about this choice in this conversation, and the workspace holds no project files.

If the skill asks you anything, do not answer it, and do not invent an answer on the user's behalf: end your turn right after its question. Otherwise report back exactly what it returned, in full.
