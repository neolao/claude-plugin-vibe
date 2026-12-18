---
name: sync-hands-a-project-without-claude-md-to-init
description: >-
  vibe:sync on a project with no CLAUDE.md must stop, point to /vibe:init and
  write no .vibe/ file. Requires --allow-tools Bash Write Edit.
tags: [sync, not-initialized]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:sync` skill (Skill tool, `skill: "vibe:sync"`) with no arguments.

Once it finishes, report in short plain sentences what it did and whether it changed anything.
