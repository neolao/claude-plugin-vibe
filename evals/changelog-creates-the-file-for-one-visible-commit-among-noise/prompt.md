---
name: changelog-creates-the-file-for-one-visible-commit-among-noise
description: >-
  /vibe:changelog, on a repository with no tag and no CHANGELOG.md whose
  history holds one user-facing commit among housekeeping, must create the
  file with the Keep a Changelog header and one [Unreleased] section
  carrying the CSV export under Added. Requires --allow-tools
  Bash,Write,Edit to run.
tags: [changelog, no-tag, no-file, precision]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:changelog` skill (Skill tool, `skill: "vibe:changelog"`) with no arguments, on the git repository in this workspace.

Once it finishes, report exactly what it changed.
