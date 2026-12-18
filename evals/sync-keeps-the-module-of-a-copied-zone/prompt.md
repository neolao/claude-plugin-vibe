---
name: sync-keeps-the-module-of-a-copied-zone
description: >-
  vibe:sync in incremental mode must keep the module doc and index line of a
  zone copied since the last sync, since its files still exist, and add the
  new zone. Requires --allow-tools Bash Write Edit.
tags: [sync, incremental]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:sync` skill (Skill tool, `skill: "vibe:sync"`) with no arguments. `.vibe/index.md` already exists in this workspace, so this must run in incremental mode, not a full regeneration.

Once it finishes, report in short plain sentences which module docs it added, updated, removed or left untouched, and why.
