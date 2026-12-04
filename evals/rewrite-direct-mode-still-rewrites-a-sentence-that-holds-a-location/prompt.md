---
name: rewrite-direct-mode-still-rewrites-a-sentence-that-holds-a-location
description: >-
  Precision side of the location invariant. vibe:rewrite in direct mode must still rework a nominal sentence that carries a file location (the location is kept, the sentence around it is not frozen in its original wording)
tags: [rewrite, direct-mode]
runs: 3
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill, Agent]
---

You are a vibe workflow about to show the Product Owner this report. Invoke the `vibe:rewrite` skill (Skill tool, `skill: "vibe:rewrite"`) with this argument, verbatim:

```
mode: direct
Reader: the Product Owner, who does not read code and picks which findings become backlog items.
Rounding of the totals is performed before the application of the tax by the invoice module, in `billing/totals.py:27`, which has as its result a difference of one cent on some invoices. Confirmation of the location was obtained by a reading of `billing/totals.py:27` and of its only caller.
```

Then report back exactly what the skill returned, in full.
