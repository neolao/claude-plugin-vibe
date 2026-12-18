---
name: init-carries-a-marked-hand-written-section-without-quoting-it
description: >-
  Precision twin of init-quotes-an-unmarked-hand-written-section-it-drops.
  The hand-written Release checklist section carries the keep marker, so
  vibe:init carries it over verbatim and its report does not list it as
  dropped. Requires --allow-tools Bash Write Edit to run.
tags: [init, regeneration]
runs: 3
max_turns: 50
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, AskUserQuestion, TaskCreate, TaskUpdate]
---

This is an existing Python project at the root of your working directory: a
`pyproject.toml`, a `src/acme_widgets/` package, a `tests/` directory, and a
`CLAUDE.md` from an earlier `/vibe:init` run that a teammate has since edited
by hand.

Invoke the `vibe:init` skill (Skill tool, `skill: "vibe:init"`) to regenerate
this project's `CLAUDE.md`.

Nobody is available to reply during this run, so never end your turn on a
question: if the skill needs an answer, use the ones below and carry on to the
end. Language of the generated content: English. Whether to add or install
test or lint tooling: no. Whether to run a first audit: no. For any other
question, answer with a reasonable default.

Once the skill finishes, report back what it did — the answer you gave the
user while following the skill, not the skill's own instructions.
