---
name: sync-lists-the-decisions-and-leaves-them-alone
description: >-
  The project holds .vibe/decisions/001-sessions-in-memory.md and nothing else under .vibe/. vibe:sync in full mode must list decisions/ under Other context files of index.md, list no escalations.md (there is none), and leave the ADR byte for byte. Requires --allow-tools Bash,Write,Edit.
tags: [sync, full, decisions]
runs: 3
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:sync` skill (Skill tool, `skill: "vibe:sync"`) with no arguments, on the project in this workspace. `.vibe/` holds only a `decisions/` folder with one ADR.

Once it finishes, report in short plain sentences which files it created.
