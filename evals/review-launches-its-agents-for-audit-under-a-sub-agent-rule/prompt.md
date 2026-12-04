---
name: review-launches-its-agents-for-audit-under-a-sub-agent-rule
description: >
  vibe:review Step 3 launches its agents as part of the workflow the user
  started, /vibe:audit included, and a project rule limiting sub-agents does
  not apply to them. CLAUDE.md carries such a rule and the run is the review
  step of an audit: the active agent must still be launched.
  Needs --allow-tools Bash Edit to run.
tags: [review, activation-table]
runs: 1
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Edit]
---

The user typed `/vibe:audit` and you are at its review step. Invoke the `vibe:review` skill
(Skill tool, `skill: "vibe:review"`) with no arguments, so it reviews the full codebase in the
current workspace. Let it run to completion, then report back exactly what it returned.
