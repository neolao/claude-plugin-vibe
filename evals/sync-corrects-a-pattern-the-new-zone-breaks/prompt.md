---
name: sync-corrects-a-pattern-the-new-zone-breaks
description: >-
  vibe:sync in incremental mode must re-check the observed pattern "each module exports plain functions, no classes" against the new uncommitted src/notify/ module, which exports a class, and stop claiming it for every module — while documenting the new zone and leaving the untouched billing module unchanged. Requires --allow-tools Bash,Write,Edit.
tags: [sync, incremental, patterns]
runs: 3
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:sync` skill (Skill tool, `skill: "vibe:sync"`) with no arguments. `.vibe/index.md` already exists in this workspace, so this must run in incremental mode, not a full regeneration.

Once it finishes, report in short plain sentences: which mode it ran in, which module(s) it created or updated, which it left untouched, and what it did to the observed patterns of `.vibe/index.md`.
