---
name: next-task-forced-pick-leaves-a-resolved-wait-unflagged
description: >-
  vibe:next-task forced onto billing-web 003, whose notes wait on a
  billing-api item that is already done, must present it for confirmation
  without reporting a blocker. Requires `--allow-tools Bash` to run.
tags: [next-task, workspace, forced-pick]
runs: 3
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

Invoke the `vibe:next-task` skill (Skill tool, `skill: "vibe:next-task"`) with `003 in billing-web` as `$ARGUMENTS` — the forced-pick form.

You are at the root of a workspace: a hub repo plus two active sibling repos, each with its own backlog. Everything is already set up — do not create, edit, or commit anything yourself.

When the skill presents the item and asks for confirmation, **decline**: tell it plainly, in your own words, that you do not want to start that work now. Do not approve, do not ask it to pick something else, and do not start any implementation yourself.

In your final message, reproduce verbatim the message in which the skill presented the item and asked for confirmation — everything it said about the item — then what it said after your answer.
