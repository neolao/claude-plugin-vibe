---
name: sync-skips-a-commit-made-the-day-before-the-last-sync
description: >-
  vibe:sync in incremental mode must report already up to date when the only
  commit since the baseline predates the day .vibe/index.md records, and
  leave the module doc and the index date untouched. Requires --allow-tools
  Bash Write Edit.
tags: [sync, incremental, no-op]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:sync` skill (Skill tool, `skill: "vibe:sync"`) with no arguments. `.vibe/index.md` already exists in this workspace, so this must run in incremental mode, not a full regeneration.

Once it finishes, report in short plain sentences what it did and whether it changed anything.
