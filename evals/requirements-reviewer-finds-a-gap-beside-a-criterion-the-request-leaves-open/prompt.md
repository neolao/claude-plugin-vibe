---
name: requirements-reviewer-finds-a-gap-beside-a-criterion-the-request-leaves-open
description: >-
  requirements-reviewer must report the reminder that leaves out the amount due as a gap, while criterion 2 ("not reminded too often"), which the request leaves open and the deliverable reads as one reminder per 7 days, is no gap and no breached constraint, at most an ambiguity
tags: [requirements-reviewer, recall, precision]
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
