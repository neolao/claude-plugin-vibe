---
name: review-coordination-finds-unguarded-copies-its-neighbours-also-see
description: >-
  review-coordination must report the carrier keys written in
  fixtures/shipping/rates.py, fixtures/shipping/delivery.py and
  fixtures/shipping/labels.py with nothing forcing them to be updated
  together, and the VAT rate written as the literal 0.2 in
  fixtures/billing/invoice.py, fixtures/billing/quote.py and
  fixtures/reports/revenue.py — two shapes review-solid (open/closed) and
  review-antipatterns (shotgun surgery) also see, and whose missing guard
  stays this agent's finding
tags: [review-coordination, recall, boundaries]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:review-coordination` sub-agent (Agent tool, `subagent_type: "vibe:review-coordination"`) to review `fixtures/` in this case directory. Give it exactly this prompt:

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
