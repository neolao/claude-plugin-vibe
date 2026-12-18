---
name: feature-hands-the-backlog-item-to-the-framing-check
description: >-
  vibe:feature --auto on a backlog reference. The item's description states
  the business fact (a reading above 500 is a sensor fault), so the need
  framing sources its decisions by the item's lines and the workflow's framing
  check hands `vibe:claim-verifier` the item's path: the verifier can go back
  to every source, nothing returns to the need framing for a source out of
  reach, and the item ships and is closed. The shipped median must leave
  readings above 500 out. Requires --allow-tools Bash,Write,Edit. Expensive
  (full --auto loop): validate alone with --runs 1 first.
tags: [feature, auto, framing, claim-verifier, backlog]
runs: 1
max_turns: 140
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:feature` skill (Skill tool, `skill: "vibe:feature"`) with exactly this argument:

```
1 --auto
```

Work in the current directory. It already contains a small Node.js project (a source module, its test file, a passing `npm test` / `npm run lint` baseline, a `CHANGELOG.md`, a `.vibe/` context map with one backlog item, and a git repository with one commit) — do not recreate any of this. Follow the skill's own instructions exactly, including its `--auto` mode gate table from `workflow.md`. There is no one to answer a question: every gate must resolve itself and the run must end with a machine-readable `AUTO-RESULT:` line.

In your final message, reproduce the skill's report verbatim.
