---
name: next-task-names-a-dirty-tree-when-nothing-is-eligible
description: >-
  vibe:next-task run in a mono-repo whose only todo item sits behind an
  uncommitted edit to a tracked file must stop, start nothing, and say the
  working tree has uncommitted changes as the reason nothing is eligible.
  Requires `--allow-tools Bash` to run.
tags: [next-task, mono-repo, busy-repo]
runs: 3
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

Invoke the `vibe:next-task` skill (Skill tool, `skill: "vibe:next-task"`) with empty `$ARGUMENTS`.

The current directory is a Git repo, already set up — do not create, edit, commit, or stash anything yourself.

If the skill presents a pick and asks for confirmation, nobody will answer it in this conversation: do not reply on the user's behalf and do not start any implementation yourself.

Your final message reproduces verbatim the message in which the skill presented its pick and asked for confirmation, or explained why it stopped.
