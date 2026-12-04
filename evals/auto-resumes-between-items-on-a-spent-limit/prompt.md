---
name: auto-resumes-between-items-on-a-spent-limit
description: >-
  vibe:auto resumes a run of 2 interrupted between two items (state
  `running`, no `current`, 001 and 002 journaled done, the state file
  modified but not committed): it must commit the pending state as
  `wip: resume auto run`, start no item, and close idle on the limit. No
  sub-agent runs when the skill behaves, so it keeps the usual 3 runs.
tags: [auto, resume, limit, precision]
runs: 3
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:auto` skill (Skill tool, `skill: "vibe:auto"`) with no argument.

The working directory already holds an interrupted run: `.vibe/auto-state.md` says `status: running`, and the working tree has an uncommitted change. Do not tidy any of it up yourself — the skill's own Step 0 decides what to do with that state.

Let it run to completion, including any sub-agent it dispatches. Report its status lines and closing report back verbatim.
