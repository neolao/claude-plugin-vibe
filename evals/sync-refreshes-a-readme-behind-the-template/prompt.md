---
name: sync-refreshes-a-readme-behind-the-template
description: >-
  vibe:sync in incremental mode must rewrite a .vibe/README.md whose lifecycle table no longer matches the skill's template — here the usage reports listed under `reports/`, a directory the plugin never writes — so that the table names `usage-reports/` and drops the stale row, while still refreshing the auth module for its new uncommitted export. Requires --allow-tools Bash,Write,Edit.
tags: [sync, incremental, readme]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:sync` skill (Skill tool, `skill: "vibe:sync"`) with no arguments. `.vibe/index.md` already exists in this workspace, so this must run in incremental mode, not a full regeneration.

Once it finishes, report in short plain sentences: which mode it ran in, which module(s) it updated and why, and whether it rewrote `.vibe/README.md`.
