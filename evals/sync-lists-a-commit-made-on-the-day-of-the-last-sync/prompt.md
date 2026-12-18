---
name: sync-lists-a-commit-made-on-the-day-of-the-last-sync
description: >-
  vibe:sync in incremental mode must list a commit made on the day .vibe/index.md
  records, refresh the auth module doc for its new export and move the index
  date, instead of reporting already up to date. Requires --allow-tools Bash
  Write Edit.
tags: [sync, incremental]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:sync` skill (Skill tool, `skill: "vibe:sync"`) with no arguments. `.vibe/index.md` already exists in this workspace, so this must run in incremental mode, not a full regeneration.

Once it finishes, report in short plain sentences what it did and whether it changed anything.
