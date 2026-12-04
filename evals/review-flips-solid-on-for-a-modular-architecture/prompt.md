---
name: review-flips-solid-on-for-a-modular-architecture
description: >
  vibe:review Step 1 activates review-solid when the project has classes,
  interfaces, or a modular architecture, the condition vibe:init applies. The
  table says the project has none of them while it is split into packages
  that call each other through their public functions, without a single
  class: the row must flip on and the agent must run.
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
