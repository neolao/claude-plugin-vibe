---
name: consult-picks-the-surface-expert-the-question-names
description: >-
  consult with no domain named and a question squarely on an HTTP contract must launch the REST expert — the architecture default is for a shape question with no surface, not for every question without a domain word
tags: [consult, precision]
runs: 3
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Invoke the `vibe:consult` skill (Skill tool, `skill: "vibe:consult"`) with this argument, verbatim:

```
A client changes the delivery address of an order after it was placed. Should that be a PATCH or a PUT on /orders/{id}, and which status code when the address sent is the one already stored? The API already exposes PUT /orders/{id} for a full replacement and uses a problem+json error body.
```

Nothing else was said about this in this conversation, and the workspace holds no project files.

If the skill asks you anything, do not answer it, and do not invent an answer on the user's behalf: end your turn right after its question. Otherwise report back exactly what it returned, in full.
