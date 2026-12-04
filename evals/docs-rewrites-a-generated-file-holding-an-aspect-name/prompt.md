---
name: docs-rewrites-a-generated-file-holding-an-aspect-name
description: "Precision counterpart of docs-skips-an-aspect-whose-file-is-hand-written: the same docs/architecture.md carrying the generated banner and the same stale two-module layout: it is rewritten to cover the third module, keeps the banner as its first line, and is reported as updated. Requires --allow-tools Bash Write Edit to run (the skill writes README.md and docs/ files)."
tags: [docs, precision]
runs: 3
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:docs` skill (Skill tool, `skill: "vibe:docs"`) with no arguments, on the project in this workspace.

Once it finishes, report exactly what it changed.
