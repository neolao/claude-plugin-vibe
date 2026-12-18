---
name: rewrite-direct-mode-tells-the-check-the-shift-it-reports
description: >-
  vibe:rewrite in direct mode, on two nominal sentences whose actor sits in an agent complement, must make the actor the subject, hand the check the rule of each rewrite and the shift it reports, and keep the rewrite with its shift line in the closing block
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
Suspension of the nightly export is carried out by the billing service as soon as an invoice has no customer, in `billing/export.py:64`. Notification of the support team is then performed by the same service through an email.
```

Then report back exactly what the skill returned, in full.
