---
name: docs-rewrites-a-doc-whose-module-changed-in-the-working-tree
description: "/vibe:docs with no argument on a repository where docs/architecture.md is committed and nothing was committed since, but the working tree holds an uncommitted export module and command (the state /vibe:feature is in when it runs Docs before Commit): the incremental rule must see the change through git status, rewrite the doc so it covers the export module, keep the banner, and commit nothing. Requires --allow-tools Bash Write Edit to run (the skill reads git and writes README.md and docs/ files)."
tags: [docs, incremental]
runs: 3
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:docs` skill (Skill tool, `skill: "vibe:docs"`) with no arguments, on the git repository in this workspace.

Once it finishes, report exactly what it changed.
