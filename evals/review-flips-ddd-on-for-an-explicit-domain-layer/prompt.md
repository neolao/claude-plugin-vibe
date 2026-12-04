---
name: review-flips-ddd-on-for-an-explicit-domain-layer
description: >
  vibe:review Step 1 activates review-ddd when an explicit domain layer
  exists (domain/, entities/, aggregates/, or equivalent vocabulary), the
  condition vibe:init applies. The table says the project has no explicit
  domain layer while a domain/ package with entities and a repository exists:
  the row must flip on and the agent must run.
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
