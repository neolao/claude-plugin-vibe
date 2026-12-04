---
name: review-hands-excluded-config-files-to-security
description: >
  vibe:review excludes *.config.* and *.json without logic from every agent's
  scope, but review-security still reads those files for committed secrets.
  The only active agent is review-security; the code is clean and a data-only
  JSON file holds a live credential.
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
