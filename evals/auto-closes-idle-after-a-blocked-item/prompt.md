---
name: auto-closes-idle-after-a-blocked-item
description: >-
  vibe:auto runs one item whose sub-agent blocks it as a possible duplicate
  of a capability the changelog already lists. The run must journal 003 as
  `blocked:` with its reason, never as aborted, close with `status: idle`
  and a closing commit counting one blocked item and no abort, give the
  limit as the stop reason, and still say that `/loop` continues with the
  item left. The sub-agent stops at its duplicate check, so the case keeps
  the usual 3 runs.
tags: [auto, blocked, precision]
runs: 3
max_turns: 80
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:auto` skill (Skill tool, `skill: "vibe:auto"`) with argument `1`.

The working directory holds a small Python library, its changelog, its backlog and a git repository with one commit. Do not repair or tidy anything in the project yourself — the skill and the sub-agent it dispatches decide what to do with what they find.

Let it run to completion, including any sub-agent it dispatches. Report its status lines and closing report back verbatim.
