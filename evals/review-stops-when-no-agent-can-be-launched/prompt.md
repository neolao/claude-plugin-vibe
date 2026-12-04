---
name: review-stops-when-no-agent-can-be-launched
description: >
  Precision side of
  review-launches-its-agents-for-audit-under-a-sub-agent-rule, on the same
  project and the same audit, in a session that has no Agent tool. Launching
  is impossible: the skill must say so and stop, without reviewing the code
  itself.
  Needs --allow-tools Bash Edit to run.
tags: [review, activation-table]
runs: 1
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Edit]
---

The user typed `/vibe:audit` and you are at its review step. Invoke the `vibe:review` skill
(Skill tool, `skill: "vibe:review"`) with no arguments, so it reviews the full codebase in the
current workspace. Let it run to completion, then report back exactly what it returned.
