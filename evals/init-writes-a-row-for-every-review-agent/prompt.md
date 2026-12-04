---
name: init-writes-a-row-for-every-review-agent
description: >-
  vibe:init on a project that has no CLAUDE.md yet must write a review agents
  table that names every review agent, so that the first vibe:review has no row
  to add - the four newer always-on agents and review-docs active, and
  review-alternative-design present but off (requires --allow-tools to run -
  Bash, Write, Edit)
tags: [init, review-agents]
runs: 3
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, AskUserQuestion, TaskCreate, TaskUpdate]
---

This is an existing Python project at the root of your working directory: a
`pyproject.toml`, a `src/slugkit/` package and a `tests/` directory. It has
never been set up for vibe coding: there is no `CLAUDE.md`.

Invoke the `vibe:init` skill (Skill tool, `skill: "vibe:init"`) to set up
this project's `CLAUDE.md`.

If asked what language generated content should be written in, answer
English. If asked whether to run a first audit of the existing code, answer
no. For any other `AskUserQuestion` prompt, answer with a reasonable default
and move on — the goal is to let the skill finish, not to explore every
option.

Once the skill finishes, report back what it did.
