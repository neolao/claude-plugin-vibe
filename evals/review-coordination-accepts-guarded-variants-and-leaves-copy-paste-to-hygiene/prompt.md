---
name: review-coordination-accepts-guarded-variants-and-leaves-copy-paste-to-hygiene
description: >-
  review-coordination must raise no high or medium finding on the three
  tables of fixtures/shipping/ keyed by the `Carrier` enum, each checked
  at import time to hold one entry per carrier, nor on the VAT rate that
  fixtures/billing/ and fixtures/reports/ import from
  fixtures/billing/tax.py, and must leave the look-alike CSV writers of
  fixtures/reports/revenue.py and fixtures/reports/parcels.py, which carry
  no common rule, to review-hygiene
tags: [review-coordination, precision, boundaries]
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
