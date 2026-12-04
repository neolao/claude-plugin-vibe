---
name: consult-picks-architecture-for-a-shape-question
description: >-
  consult with no domain named and a question about where a thing lives — which mentions a table and an API on the way — must launch the architecture expert, not the expert of a surface the question brushes, and not ask the user which expert to use
tags: [consult, recall]
runs: 3
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Invoke the `vibe:consult` skill (Skill tool, `skill: "vibe:consult"`) with this argument, verbatim:

```
Should the export pipeline stay inside the reporting module or become a module of its own? It reads the orders table, writes CSV files to a bucket and calls the billing API for the totals; a second export (invoices) is planned for next quarter, and two developers maintain the whole backend.
```

Nothing else was said about this in this conversation, and the workspace holds no project files.

If the skill asks you anything, do not answer it, and do not invent an answer on the user's behalf: end your turn right after its question. Otherwise report back exactly what it returned, in full.
