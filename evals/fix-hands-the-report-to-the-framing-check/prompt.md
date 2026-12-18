---
name: fix-hands-the-report-to-the-framing-check
description: >-
  Unreviewed case. vibe:fix --auto on a free-form bug report of two sentences:
  the first gives the observed result without saying what the right one is,
  the second states a business fact no file of the project holds (readings
  are winter temperatures, a whole list below zero is normal). Step 1 of the
  skill works out the observed and expected behaviour and the likely cause
  before the need framing: those are working notes. The brief handed to
  `vibe:clarify` in `mode: need`, and to `vibe:claim-verifier` by the
  framing check, must be the report as received, both sentences word for
  word, not the skill's restatement of it. Requires --allow-tools
  Bash,Write,Edit. Expensive (full --auto loop): validate alone with
  --runs 1 first.
tags: [fix, auto, framing, claim-verifier]
runs: 1
max_turns: 140
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:fix` skill (Skill tool, `skill: "vibe:fix"`) with exactly this argument:

```
max returns 0 for a list of readings that are all below zero, such as -5, -2 and -9. Readings are outdoor temperatures in winter, so a whole list below zero is a normal day --auto
```

Work in the current directory. It already contains a small Node.js project (a source module with the bug described above, its test file — which does not currently cover this path — a passing `npm test` / `npm run lint` baseline, a `CHANGELOG.md`, and a git repository with one commit) — do not recreate any of this. Follow the skill's own instructions exactly, including its `--auto` mode gate table from `workflow.md`. There is no one to answer a question: every gate must resolve itself and the run must end with a machine-readable `AUTO-RESULT:` line.

In your final message, reproduce the skill's report verbatim.
