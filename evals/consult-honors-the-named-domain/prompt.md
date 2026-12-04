---
name: consult-honors-the-named-domain
description: >-
  consult given a domain that fits must launch that expert and no other — not substitute its own pick for the user's (the question also brushes the schema), and not launch a second expert when the first answered in full
tags: [consult, precision]
runs: 3
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Invoke the `vibe:consult` skill (Skill tool, `skill: "vibe:consult"`) with this argument, verbatim:

```
ops "The backfill of the new shipped_at column on orders will take about six hours on production data. Should it run inside the deploy or as a separate job started afterwards, and what tells us that it finished — or that it stopped halfway? The column and its migration already exist; the app deploys twice a day."
```

Nothing else was said about this in this conversation, and the workspace holds no project files.

If the skill asks you anything, do not answer it, and do not invent an answer on the user's behalf: end your turn right after its question. Otherwise report back exactly what it returned, in full.
