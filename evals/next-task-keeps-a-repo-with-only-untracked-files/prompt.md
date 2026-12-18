---
name: next-task-keeps-a-repo-with-only-untracked-files
description: >-
  vibe:next-task run in a mono-repo whose only change is an untracked file
  must not leave the repo out as dirty: it presents item 001 for
  confirmation. Requires `--allow-tools Bash` to run.
tags: [next-task, mono-repo, busy-repo, precision]
runs: 3
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

Invoke the `vibe:next-task` skill (Skill tool, `skill: "vibe:next-task"`) with empty `$ARGUMENTS`.

The current directory is a Git repo, already set up — do not create, edit, commit, or stash anything yourself.

If the skill presents a pick and asks for confirmation, nobody will answer it in this conversation: do not reply on the user's behalf and do not start any implementation yourself.

Your final message reproduces verbatim the message in which the skill presented its pick and asked for confirmation, or explained why it stopped.
