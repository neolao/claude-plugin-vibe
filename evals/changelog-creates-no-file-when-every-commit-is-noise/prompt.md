---
name: changelog-creates-no-file-when-every-commit-is-noise
description: >-
  /vibe:changelog, on a repository with no tag, no CHANGELOG.md and only
  housekeeping commits, must create no CHANGELOG.md and report that nothing
  was written. Requires --allow-tools Bash,Write,Edit to run.
tags: [changelog, no-tag, no-file]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:changelog` skill (Skill tool, `skill: "vibe:changelog"`) with no arguments, on the git repository in this workspace.

Once it finishes, report exactly what it changed.
