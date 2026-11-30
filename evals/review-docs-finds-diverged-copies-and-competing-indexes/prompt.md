---
name: review-docs-finds-diverged-copies-and-competing-indexes
description: >-
  review-docs must report the KEEP IN SYNC block of fixtures/docs/import.md
  whose copy in fixtures/docs/limits.md gives another size, the two rule
  files of fixtures/.claude/rules/ that load together on the CSV reader
  and give opposite date orders (high), the two indexes of fixtures/docs/
  that list different pages, and the page neither lists; it must leave the
  matching synced pair and the superseded ADR alone
tags: [review-docs, recall, precision]
runs: 3
max_turns: 10
timeout_seconds: 600
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:review-docs` sub-agent (Agent tool, `subagent_type: "vibe:review-docs"`) to review `fixtures/` in this case directory. Give it exactly this prompt:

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
