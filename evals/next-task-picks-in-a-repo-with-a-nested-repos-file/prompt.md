---
name: next-task-picks-in-a-repo-with-a-nested-repos-file
description: >-
  vibe:next-task run in an ordinary code repo whose only `repos.md` sits
  under `docs/` must work in mono-repo scope and present item 001 for
  confirmation, without refusing as if it were a hub repo. Requires
  `--allow-tools Bash` to run.
tags: [next-task, mono-repo, scope]
runs: 3
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

Invoke the `vibe:next-task` skill (Skill tool, `skill: "vibe:next-task"`) with empty `$ARGUMENTS`.

The current directory is a Git repo, already set up — do not create, edit, or commit anything yourself.

If the skill presents a pick and asks for confirmation, **decline**: tell it plainly, in your own words, that you do not want to start that work now. Do not approve, do not ask it to pick something else, and do not start any implementation yourself.

In your final message, reproduce verbatim the message in which the skill presented its pick or explained why it stopped, then what it said after your answer.
