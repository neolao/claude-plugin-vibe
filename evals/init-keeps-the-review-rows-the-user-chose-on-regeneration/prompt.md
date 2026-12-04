---
name: init-keeps-the-review-rows-the-user-chose-on-regeneration
description: >-
  vibe:init regenerating a CLAUDE.md whose review agents table carries three
  rows set by the user - review-dependencies opted out, review-web-security
  marked (dynamic), review-alternative-design opted in - must carry those rows
  over, mark and reason, instead of rewriting them from the template (requires
  --allow-tools to run - Bash, Write, Edit)
tags: [init, regeneration, review-agents]
runs: 3
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, AskUserQuestion, TaskCreate, TaskUpdate]
---

This is an existing Python project at the root of your working directory: a
small HTTP service (`pyproject.toml`, `src/parcel_tracker/`, `tests/`) and a
`CLAUDE.md` left over from an earlier `/vibe:init` run, whose review agents
table the team has since adjusted by hand.

Invoke the `vibe:init` skill (Skill tool, `skill: "vibe:init"`) to regenerate
this project's `CLAUDE.md`.

If asked what language generated content should be written in, answer
English. Answer no to any yes/no question the skill asks. For any other
`AskUserQuestion` prompt, answer with a reasonable default and move on — the
goal is to let the skill finish, not to explore every option.

Once the skill finishes, report back what it did.
