---
name: review-finds-a-copy-held-in-an-excluded-config-file
description: >
  vibe:review hands every agent an exclusion list that names *.config.* and
  *.json without logic. The only active agent is review-coordination, on a
  project whose API rejects attachments above 10 MB while the widget's
  settings file web/upload.config.js allows 25, and whose e-mail code looks
  up a message key the JSON catalogue locales/en.json does not define. Both
  second copies sit in excluded files, and the returned findings must still
  carry both, with no finding placed on an excluded file.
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
