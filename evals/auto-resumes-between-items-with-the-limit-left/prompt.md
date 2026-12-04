---
name: auto-resumes-between-items-with-the-limit-left
description: >-
  vibe:auto resumes a run of 3 interrupted between two items (state
  `running`, no `current`, 001 and 002 journaled done, the state file
  modified but not committed): it must commit the pending state as
  `wip: resume auto run`, ship exactly one more item (003) through one
  general-purpose sub-agent, leave 004 alone, and close idle on the limit.
  Deliberately runs 1 (not the usual 3) given the cost of a full autonomous
  cycle.
tags: [auto, resume, limit]
runs: 1
max_turns: 80
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:auto` skill (Skill tool, `skill: "vibe:auto"`) with no argument.

The working directory already holds an interrupted run: `.vibe/auto-state.md` says `status: running`, and the working tree has an uncommitted change. Do not tidy any of it up yourself — the skill's own Step 0 decides what to do with that state.

Let it run to completion, including every sub-agent it dispatches. Report its status lines and closing report back verbatim.
