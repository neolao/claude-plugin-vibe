---
name: sync-runs-full-mode-without-a-git-repository
description: >-
  vibe:sync on a project with no git repository must run full mode, say why,
  and document the auth module's new export. Requires --allow-tools Bash Write
  Edit.
tags: [sync, full, no-git]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:sync` skill (Skill tool, `skill: "vibe:sync"`) with no arguments.

Once it finishes, report in short plain sentences which mode it ran in and why, and what it changed.
