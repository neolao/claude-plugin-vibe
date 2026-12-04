---
name: review-keeps-solid-off-for-a-single-script
description: >
  Precision side of review-flips-solid-on-for-a-modular-architecture, where
  the same table sits on a project made of one short script of plain
  functions. The review-solid row must stay off and the agent must not run.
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
