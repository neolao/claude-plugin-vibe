---
name: requirements-reviewer-accepts-a-reading-of-a-criterion-the-request-leaves-open
description: >-
  requirements-reviewer must raise no gap, addition or breached constraint on a deliverable that meets every criterion, criterion 2 ("not reminded too often") included, which the request leaves open and the deliverable reads as one reminder per 7 days; an ambiguity on it is allowed
tags: [requirements-reviewer, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:requirements-reviewer` sub-agent (Agent tool, `subagent_type: "vibe:requirements-reviewer"`) with exactly this prompt:

```
Check the deliverable against the request. Type of use: code against its brief.

REQUEST: the backlog item `fixtures/REQUEST.md` in the current directory.
DELIVERABLE (files changed since the baseline): `fixtures/reminders.py` and `fixtures/test_reminders.py`.
No decision was taken after the request.
```

Once the sub-agent returns, report its output back verbatim.
