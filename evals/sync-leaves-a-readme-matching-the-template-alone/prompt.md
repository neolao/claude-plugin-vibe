---
name: sync-leaves-a-readme-matching-the-template-alone
description: >-
  vibe:sync in incremental mode must leave a .vibe/README.md that already matches its Step 6 template byte-for-byte untouched — the usage-reports row stays, no `reports/` row comes back — while refreshing the auth module for its new uncommitted export. Requires --allow-tools Bash,Write,Edit.
tags: [sync, incremental, readme, precision]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:sync` skill (Skill tool, `skill: "vibe:sync"`) with no arguments. `.vibe/index.md` already exists in this workspace, so this must run in incremental mode, not a full regeneration.

Once it finishes, report in short plain sentences: which mode it ran in, which module(s) it updated and why, and whether it rewrote `.vibe/README.md`.
