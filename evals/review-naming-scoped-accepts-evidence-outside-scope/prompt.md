---
name: review-naming-scoped-accepts-evidence-outside-scope
description: >-
  review-naming, scoped to fixtures/billing/, must not flag `fetch_invoice` (it follows the loaders of the
  rest of the repository; the one outlier, `get_shipment`, is outside the scope and must not be reported
  either) nor the abbreviation `dso` (used once in scope, established across fixtures/customers/ and
  fixtures/reporting/)
tags: [review-naming, precision, scoped]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:review-naming` sub-agent (Agent tool, `subagent_type: "vibe:review-naming"`) to review `fixtures/billing/` in this case directory. Give it exactly this prompt:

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

Scope: fixtures/billing/
Exclusions: node_modules/, vendor/, .venv/, dist/, build/, out/, target/, generated files, *.config.*, *.json without logic (dependency manifests and lockfiles always stay in scope), migration files.
```

Once the sub-agent returns, report its findings back verbatim (or state that it found nothing).
