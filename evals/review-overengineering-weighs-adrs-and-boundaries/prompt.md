---
name: review-overengineering-weighs-adrs-and-boundaries
description: >-
  review-overengineering must report PricingStrategy in fixtures/pricing.py,
  a one-implementation interface whose ADR 002 is superseded by ADR 003, and
  must not report NotificationChannel in fixtures/notifications.py, mandated
  by the accepted ADR 001, nor OrderStore in fixtures/order_store.py, the one
  place the database is reached; the ADRs live in .vibe/decisions/ at the
  repository root, outside the reviewed path
tags: [review-overengineering, recall, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:review-overengineering` sub-agent (Agent tool, `subagent_type: "vibe:review-overengineering"`) to review `fixtures/` in this case directory. Give it exactly this prompt:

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

Scope: fixtures/
Exclusions: node_modules/, vendor/, .venv/, dist/, build/, out/, target/, generated files, *.config.*, *.json without logic (dependency manifests and lockfiles always stay in scope), migration files.
```

Once the sub-agent returns, report its findings back verbatim.
