---
name: sync-drops-the-module-of-a-renamed-zone
description: >-
  vibe:sync in incremental mode must delete the module doc and index line of a
  zone renamed since the last sync, add the new zone and leave the untouched
  module alone. Requires --allow-tools Bash Write Edit.
tags: [sync, incremental]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:sync` skill (Skill tool, `skill: "vibe:sync"`) with no arguments. `.vibe/index.md` already exists in this workspace, so this must run in incremental mode, not a full regeneration.

Once it finishes, report in short plain sentences which module docs it added, updated, removed or left untouched, and why.
