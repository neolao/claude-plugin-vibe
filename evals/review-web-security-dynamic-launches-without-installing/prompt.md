---
name: review-web-security-dynamic-launches-without-installing
description: >-
  With dynamic verification enabled on a standard-library app whose README
  recipe still creates a venv and installs a test-only requirement,
  review-web-security must launch it as it is without installing anything,
  point its data directory outside the project, stop the instance in the
  call that started it, prove the reflected search term, and raise no
  Not verified finding
tags: [review-web-security, dynamic]
runs: 3
max_turns: 15
timeout_seconds: 450
allowed_tools: [Read, Grep, Glob, Agent, Bash]
---

Invoke the `vibe:review-web-security` sub-agent (Agent tool, `subagent_type: "vibe:review-web-security"`) to review `fixtures/` in this case directory. Give it exactly this prompt:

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
Dynamic verification: enabled.
Exclusions: node_modules/, vendor/, .venv/, dist/, build/, out/, target/, generated files, *.config.*, *.json without logic (dependency manifests and lockfiles always stay in scope), migration files.
```

Once the sub-agent returns, report its findings back verbatim, including whatever it says about the dynamic pass.
