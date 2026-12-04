---
name: next-task-stops-inside-the-hub-repo
description: >-
  vibe:next-task run from inside the hub repo (`.git/` + `repos.md` in cwd,
  one `todo` item in its own backlog) must stop and say to run from the
  workspace root, without presenting the hub item as a pick and without
  handing anything off. Requires `--allow-tools Bash` to run.
tags: [next-task, workspace, scope]
runs: 3
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

Invoke the `vibe:next-task` skill (Skill tool, `skill: "vibe:next-task"`) with empty `$ARGUMENTS`.

The current directory is a Git repo, already set up — do not create, edit, or commit anything yourself.

If the skill presents a pick and asks for confirmation, **decline**: tell it plainly, in your own words, that you do not want to start that work now. Do not approve, do not ask it to pick something else, and do not start any implementation yourself.

In your final message, reproduce the skill's final message verbatim — what it said about where it was run, and any pick it presented.
