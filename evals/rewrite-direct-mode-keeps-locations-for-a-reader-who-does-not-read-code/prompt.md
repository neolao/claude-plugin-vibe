---
name: rewrite-direct-mode-keeps-locations-for-a-reader-who-does-not-read-code
description: >-
  vibe:rewrite in direct mode, on a findings report written for a reader who does not read code, must return the report with every file location and the command kept character for character, and every fact kept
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
Application of the loyalty discount is performed twice by the checkout when a basket holds a gift card, in `billing/discount.py:42`, with the consequence of an undercharge of the customer on such baskets. Truncation of the invoice list at fifty lines is carried out without any warning by the export, in `billing/export.py:118`. Reproduction of both was achieved by a run of `pytest tests/billing -k gift`, with two failing tests.
```

Then report back exactly what the skill returned, in full.
