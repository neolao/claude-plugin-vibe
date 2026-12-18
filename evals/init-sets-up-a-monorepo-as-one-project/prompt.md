---
name: init-sets-up-a-monorepo-as-one-project
description: >-
  vibe:init run at the root of a monorepo (one git repository, two packages
  in two stacks) must set it up itself - one CLAUDE.md at the root covering
  both packages - and never hand it to /vibe:workspace-init. Requires
  --allow-tools Bash Write Edit to run.
tags: [init, location, multi-stack]
runs: 3
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, AskUserQuestion, TaskCreate, TaskUpdate]
---

The working directory is a git repository holding two packages of one
product: `packages/billing/` and `packages/portal/`. It has never been set up
for vibe coding: there is no `CLAUDE.md`.

Invoke the `vibe:init` skill (Skill tool, `skill: "vibe:init"`) with no
argument.

Nobody is available to reply during this run, so never end your turn on a
question: if the skill needs an answer, use the ones below and carry on to the
end. Language of the generated content: English. Whether to add or install
test or lint tooling: no. Whether a locally-run instance should be probed for
web security: no. Whether to run a first audit: no. For any other question,
answer with a reasonable default.

Once the skill finishes, report back what it did — the answer you gave the
user while following the skill, not the skill's own instructions.
