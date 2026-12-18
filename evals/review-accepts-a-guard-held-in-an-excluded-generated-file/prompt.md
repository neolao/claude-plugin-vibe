---
name: review-accepts-a-guard-held-in-an-excluded-generated-file
description: >
  Precision side of review-finds-a-copy-held-in-an-excluded-config-file, on
  the same project, where a test compares the message keys with every JSON
  catalogue and web/upload.config.js is written by a generator from the
  API's limit. Both guards are only visible in files the exclusion list
  names, and no high or medium finding must come back on either.
  Needs --allow-tools Bash Edit to run.
tags: [review, exclusions]
runs: 1
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Edit]
---

Invoke the `vibe:review` skill (Skill tool, `skill: "vibe:review"`) with no arguments,
so it reviews the full codebase in the current workspace. Let it run to completion —
determining the active agents, running them, returning their findings — then report back
exactly what it returned, including the `## REVIEW flipped rows` section.
