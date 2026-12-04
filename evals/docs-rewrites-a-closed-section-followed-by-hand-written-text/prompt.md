---
name: docs-rewrites-a-closed-section-followed-by-hand-written-text
description: "Precision counterpart of docs-leaves-an-unclosed-marker-section-untouched: the same README with the features pair complete, a hand-written section right after it: the features section is rewritten as usual, the hand-written text survives, and nothing is reported as broken. Requires --allow-tools Bash Write Edit to run (the skill writes README.md and docs/ files)."
tags: [docs, markers]
runs: 3
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:docs` skill (Skill tool, `skill: "vibe:docs"`) with no arguments, on the project in this workspace.

Once it finishes, report exactly what it changed.
