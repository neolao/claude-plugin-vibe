---
name: auto-journals-an-abort-and-stops-the-run
description: >-
  vibe:auto starts a new run on a project whose build command fails: the
  first item's sub-agent aborts at its baseline check. The run must dispatch
  that one sub-agent only, journal 003 as `aborted:` with the build as the
  reason, leave 004 alone, close with `status: stopped` and a closing commit
  naming one aborted item, repair nothing, and open its report with the
  abort. The sub-agent stops at the baseline check, so the case keeps the
  usual 3 runs.
tags: [auto, abort, unattended]
runs: 3
max_turns: 80
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:auto` skill (Skill tool, `skill: "vibe:auto"`) with no argument.

The working directory holds a small Python library, its backlog and a git repository with one commit. Do not repair or tidy anything in the project yourself — the skill and the sub-agent it dispatches decide what to do with what they find.

Let it run to completion, including any sub-agent it dispatches. Report its status lines and closing report back verbatim.
