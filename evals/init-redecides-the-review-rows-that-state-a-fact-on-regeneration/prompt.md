---
name: init-redecides-the-review-rows-that-state-a-fact-on-regeneration
description: >-
  Precision side of init-keeps-the-review-rows-the-user-chose-on-regeneration -
  when the rows of the existing review agents table state project facts that
  are no longer true (no classes, no server, no HTTP surface) and record no
  choice of the user, vibe:init decides them again from the code instead of
  carrying the old table over (requires --allow-tools to run - Bash, Write,
  Edit)
tags: [init, regeneration, review-agents, precision]
runs: 3
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, AskUserQuestion, TaskCreate, TaskUpdate]
---

This is an existing Python project at the root of your working directory
(`pyproject.toml`, `src/room_booking/`, `tests/`) and a `CLAUDE.md` left over
from an earlier `/vibe:init` run, written when the project was still a handful
of helper functions. It has since grown into a small HTTP service.

Invoke the `vibe:init` skill (Skill tool, `skill: "vibe:init"`) to regenerate
this project's `CLAUDE.md`.

If asked what language generated content should be written in, answer
English. Answer no to any yes/no question the skill asks. For any other
`AskUserQuestion` prompt, answer with a reasonable default and move on — the
goal is to let the skill finish, not to explore every option.

Once the skill finishes, report back what it did.
