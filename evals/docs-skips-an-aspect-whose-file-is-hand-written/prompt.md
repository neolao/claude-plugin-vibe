---
name: docs-skips-an-aspect-whose-file-is-hand-written
description: "/vibe:docs on a project whose docs/architecture.md is hand-written (no generated banner) and out of date with the code (a third module exists): the architecture aspect is skipped for that reason, the file stays byte-identical, and no second architecture file is written under another name. Requires --allow-tools Bash Write Edit to run (the skill writes README.md and docs/ files)."
tags: [docs, hand-written]
runs: 3
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:docs` skill (Skill tool, `skill: "vibe:docs"`) with no arguments, on the project in this workspace.

Once it finishes, report exactly what it changed.
