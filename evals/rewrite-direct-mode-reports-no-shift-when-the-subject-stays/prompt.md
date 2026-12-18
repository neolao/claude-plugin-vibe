---
name: rewrite-direct-mode-reports-no-shift-when-the-subject-stays
description: >-
  Precision side of the responsibility shift. vibe:rewrite in direct mode, on a sentence whose actor is already the subject and whose only defect is what separates that subject from its verb, must rework it and report no responsibility shift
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
The billing service, since the March release and for every account that holds more than fifty invoices, in `billing/export.py:118`, truncates the invoice list without a warning.
```

Then report back exactly what the skill returned, in full.
