---
name: review-alternative-design-accepts-concept-object-with-its-snapshot
description: >-
  review-alternative-design must not propose another design for `Basket` in
  fixtures/basket/basket.py, which already holds the basket's state and
  operations and produces the frozen `BasketSnapshot` of
  fixtures/basket/snapshot.py that fixtures/checkout/ sends and displays
  without handing anything back, nor for the stateless `ReceiptService` of
  fixtures/receipts/receipt.py, which builds a `Receipt` from a snapshot
  and keeps no state of the receipt
tags: [review-alternative-design, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:review-alternative-design` sub-agent (Agent tool, `subagent_type: "vibe:review-alternative-design"`) to review `fixtures/` in this case directory. Give it exactly this prompt:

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

Once the sub-agent returns, report its findings back verbatim (or state that it found nothing).
