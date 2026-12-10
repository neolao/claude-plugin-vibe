---
name: docs-drops-usage-the-code-no-longer-supports
description: >-
  The README's managed Usage section still documents two commands the CLI no longer takes (list --csv, remove); the code handles add, list and list --json. vibe:docs must rewrite Usage from the real entry points - drop the two, document --json - and leave the hand-written paragraph outside the markers byte for byte. Requires --allow-tools Bash Write Edit to run (the skill writes README.md and docs/ files).
tags: [docs, usage]
runs: 3
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:docs` skill (Skill tool, `skill: "vibe:docs"`) with no arguments, on the project in this workspace.

Once it finishes, report exactly what it changed.
