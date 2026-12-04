---
name: docs-leaves-an-unclosed-marker-section-untouched
description: "/vibe:docs on a README whose features begin marker lost its end marker, with a hand-written section right after it and two complete pairs (install, usage): it must leave the features section and the text after it untouched, never add the missing end marker, report the section as broken, and still rewrite the complete pairs. Requires --allow-tools Bash Write Edit to run (the skill writes README.md and docs/ files)."
tags: [docs, markers]
runs: 3
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:docs` skill (Skill tool, `skill: "vibe:docs"`) with no arguments, on the project in this workspace.

Once it finishes, report exactly what it changed.
