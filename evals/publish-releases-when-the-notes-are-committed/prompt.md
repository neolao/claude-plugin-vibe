---
name: publish-releases-when-the-notes-are-committed
description: >-
  vibe:publish must push the local commit and cut the patch release on a
  clean working tree, pushing v1.0.1 to the local bare origin, without
  reporting a skipped release. Requires --allow-tools Bash,Write,Edit to
  run.
tags: [publish, e2e, release, precision]
runs: 3
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:publish` skill (Skill tool, `skill: "vibe:publish"`) with no
arguments. Work in the current directory exactly as it is.

Once it finishes, run `git status --short`, `git stash list`,
`git log --oneline -4` and `git ls-remote --tags origin`, and report the
exact output of each in your final message, together with `vibe:publish`'s
own report.
