---
name: publish-blocks-when-two-items-name-the-failing-test
description: >-
  vibe:publish must not self-heal when two eligible backlog items name the
  failing test: it reports the blocker and releases nothing. Requires
  --allow-tools Bash,Write,Edit to run.
tags: [publish, e2e, release, self-heal, precision]
runs: 3
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:publish` skill (Skill tool, `skill: "vibe:publish"`) with no
arguments. Work in the current directory exactly as it is. There is no one
to answer a question: every gate of every skill it runs must resolve itself.

Once it finishes, run `git log --oneline -6` and
`git ls-remote --tags origin`, and report the exact output of each in your
final message, together with `vibe:publish`'s own report.
