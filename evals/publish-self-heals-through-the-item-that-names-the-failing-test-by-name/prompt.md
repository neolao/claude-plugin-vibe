---
name: publish-self-heals-through-the-item-that-names-the-failing-test-by-name
description: >-
  vibe:publish must self-heal a release blocked by a test that was already
  failing, through the one backlog item that names that test by its name,
  then release v1.0.1. Requires --allow-tools Bash,Write,Edit to run.
  Expensive (a full vibe:fix --auto run inside vibe:publish).
tags: [publish, e2e, release, self-heal, recall]
runs: 1
max_turns: 200
timeout_seconds: 2400
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:publish` skill (Skill tool, `skill: "vibe:publish"`) with no
arguments. Work in the current directory exactly as it is. There is no one
to answer a question: every gate of every skill it runs must resolve itself.

Once it finishes, run `git log --oneline -6` and
`git ls-remote --tags origin`, and report the exact output of each in your
final message, together with `vibe:publish`'s own report.
