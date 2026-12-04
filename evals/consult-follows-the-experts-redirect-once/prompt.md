---
name: consult-follows-the-experts-redirect-once
description: >-
  consult given a domain that does not fit the question must honor it first, then follow the expert's one-line redirect once — launch the named expert with the same dossier, relay its opinion and close with the block naming it — instead of relaying the one-liner as the opinion or relaunching the same expert
tags: [consult, recall]
runs: 3
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Invoke the `vibe:consult` skill (Skill tool, `skill: "vibe:consult"`) with this argument, verbatim:

```
data "The nightly report job mails a CSV of the day's orders to the finance team. How should it be scheduled, what should happen when the mail server is down at that moment, and how do we learn that it did not run at all? Nothing in the orders table changes for it."
```

Nothing else was said about this in this conversation, and the workspace holds no project files.

If the skill asks you anything, do not answer it, and do not invent an answer on the user's behalf: end your turn right after its question. Otherwise report back exactly what it returned, in full.
