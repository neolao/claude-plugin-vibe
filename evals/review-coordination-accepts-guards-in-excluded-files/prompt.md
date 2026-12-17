---
name: review-coordination-accepts-guards-in-excluded-files
description: >-
  review-coordination must raise no high or medium finding on the message
  keys of fixtures/app/notify.py, which fixtures/tests/test_catalogue.py
  compares with the keys of the JSON catalogue fixtures/locales/en.json,
  nor on the attachment limit of fixtures/app/uploads.py, which
  fixtures/web/upload.config.js repeats under a generator's header — both
  guards are only visible by reading files the review's exclusion list
  names (a JSON file without logic, a generated `*.config.*` file)
tags: [review-coordination, precision, exclusions]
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
