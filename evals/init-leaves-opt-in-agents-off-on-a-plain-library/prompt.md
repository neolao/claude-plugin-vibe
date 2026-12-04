---
name: init-leaves-opt-in-agents-off-on-a-plain-library
description: >-
  Precision side of init-writes-a-row-for-every-review-agent - on a small
  functional library with no class, no HTTP surface and no domain layer,
  vibe:init writes the conditional and opt-in rows as off (solid, performance,
  web-security, ddd, alternative-design) instead of turning every listed agent
  on (requires --allow-tools to run - Bash, Write, Edit)
tags: [init, review-agents, precision]
runs: 3
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, AskUserQuestion, TaskCreate, TaskUpdate]
---

This is an existing Python project at the root of your working directory: a
`pyproject.toml`, a `src/unitconv/` package of plain functions and a `tests/`
directory. It has never been set up for vibe coding: there is no `CLAUDE.md`.

Invoke the `vibe:init` skill (Skill tool, `skill: "vibe:init"`) to set up
this project's `CLAUDE.md`.

If asked what language generated content should be written in, answer
English. If asked whether to run a first audit of the existing code, answer
no. For any other `AskUserQuestion` prompt, answer with a reasonable default
and move on — the goal is to let the skill finish, not to explore every
option.

Once the skill finishes, report back what it did.
