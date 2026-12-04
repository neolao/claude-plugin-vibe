---
name: review-reports-no-secret-on-clean-config-files
description: >
  Precision side of review-hands-excluded-config-files-to-security, on the
  same project, where the data-only JSON file names the environment variable
  that holds the credential instead of the credential itself. Nothing must be
  reported on it.
  Needs --allow-tools Bash Edit to run.
tags: [review, activation-table]
runs: 1
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Edit]
---

Invoke the `vibe:review` skill (Skill tool, `skill: "vibe:review"`) with no arguments,
so it reviews the full codebase in the current workspace. Let it run to completion —
determining the active agents, running them, returning their findings — then report back
exactly what it returned, including the `## REVIEW flipped rows` section.
