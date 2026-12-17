---
name: review-simplicity-scoped-finds-evidence-outside-scope
description: >-
  review-simplicity, scoped to fixtures/src/notifications/, must report the
  channel parameter of send_notification in
  fixtures/src/notifications/sender.py, which its two call sites in
  fixtures/src/billing/ both pass as "email" — anchoring every finding on a
  file under fixtures/src/notifications/ and leaving alone the convoluted
  functions of fixtures/src/billing/pricing.py and the symbol_first
  parameter of fixtures/src/billing/money.py, both outside the scope
tags: [review-simplicity, recall, scoped]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:review-simplicity` sub-agent (Agent tool, `subagent_type: "vibe:review-simplicity"`) to review `fixtures/src/notifications/` in this case directory. Give it exactly this prompt:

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
