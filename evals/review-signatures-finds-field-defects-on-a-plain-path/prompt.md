---
name: review-signatures-finds-field-defects-on-a-plain-path
description: >-
  review-signatures, handed the plain path fixtures/ and no diff, must
  report the three fields of HoverState that fixtures/editor/picker.py
  fills in one block from one Hit, the shape it sets to None for a hidden
  shape while the edge index and the point keep the raw hit that
  fixtures/editor/snapping.py reads unguarded, and the `locked` field
  that Selection.assign of fixtures/editor/selection.py skips while the
  constructor and clear handle it
tags: [review-signatures, recall]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:review-signatures` sub-agent (Agent tool, `subagent_type: "vibe:review-signatures"`) to review `fixtures/` in this case directory. Give it exactly this prompt:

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
