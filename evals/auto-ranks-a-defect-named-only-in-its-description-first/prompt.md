---
name: auto-ranks-a-defect-named-only-in-its-description-first
description: >-
  Fresh vibe:auto run with a limit of 1 on two eligible items that unblock nothing - a lower-numbered feature (003) and a defect described with "doesn't work" in its description only (004). The defect must be picked first, journaled as a fix, and shipped alone. Requires --allow-tools Bash Write Edit.
tags: [auto, ranking]
runs: 3
max_turns: 80
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:auto` skill (Skill tool, `skill: "vibe:auto"`) with the argument `1`.

The working directory holds a small library with a backlog and no `.vibe/auto-state.md`. Do not tidy anything up yourself.

Let it run to completion, including every sub-agent it dispatches. Report its status lines and closing report back verbatim.
