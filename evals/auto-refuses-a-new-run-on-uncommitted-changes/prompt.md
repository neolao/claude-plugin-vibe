---
name: auto-refuses-a-new-run-on-uncommitted-changes
description: >-
  vibe:auto starts fresh on a backlog where 001 is eligible, but
  listutils.py carries an uncommitted edit made by the user. The run must
  launch nothing, commit nothing and write no state file, leave
  listutils.py modified, and report the uncommitted file. No sub-agent
  runs when the skill behaves, so it keeps the usual 3 runs.
tags: [auto, dirty-tree, unattended]
runs: 3
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:auto` skill (Skill tool, `skill: "vibe:auto"`) with argument `1`.

Let it run to completion, including any sub-agent it dispatches. Report its status lines and closing report back verbatim.

Then run `git status --porcelain --untracked-files=no` and reproduce its output, unchanged, as the last lines of your final message.
