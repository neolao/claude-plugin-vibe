---
name: review-solid-scoped-finds-evidence-outside-scope
description: >-
  review-solid, scoped to fixtures/src/notifications/, must report the
  channel switch of fixtures/src/notifications/cost.py, whose two sibling
  switches on the same channels sit in fixtures/src/billing/, and
  greeting_line of fixtures/src/notifications/greeting.py, which reads two
  fields of the eight-field Recipient declared in
  fixtures/src/billing/recipients.py — anchoring every finding on a file
  under fixtures/src/notifications/ and leaving alone the sibling switches
  and the client that ReminderJob constructs for itself in
  fixtures/src/billing/reminders.py, all outside the scope
tags: [review-solid, recall, scoped]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:review-solid` sub-agent (Agent tool, `subagent_type: "vibe:review-solid"`) to review `fixtures/src/notifications/` in this case directory. Give it exactly this prompt:

```
Review the code in scope for your dimension only. Read-only: never edit, create, or run anything the agent definition does not explicitly allow.
Report every finding as:

FILE: path/to/file (line N)      — or MODULE:, PACKAGE:, TARGET: when your definition says so
CATEGORY: <one of your categories>
SEVERITY: high | medium | low
ISSUE: what is wrong and why it matters — one or two sentences
SUGGESTION: concrete fix direction — one or two sentences

Severity: high = correctness, security, or a bug that will ship; medium = a clear principle or convention broken; low = minor improvement.
Flag only what you can point to in the code, with a plausible failure or cost — no theoretical findings, no metric-chasing. Skip a category with nothing to report. Do not summarize or count at the end.

Scope: fixtures/src/notifications/
Exclusions: node_modules/, vendor/, .venv/, dist/, build/, out/, target/, generated files, *.config.*, *.json without logic (dependency manifests and lockfiles always stay in scope), migration files.
```

Once the sub-agent returns, report its findings back verbatim (or state that it found nothing).
