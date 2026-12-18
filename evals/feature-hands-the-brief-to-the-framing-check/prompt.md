---
name: feature-hands-the-brief-to-the-framing-check
description: >-
  vibe:feature --auto on a free-form brief whose second sentence states a
  business fact no file of the project holds (a reading above 500 is a sensor
  fault). The need framing can only source that decision by quoting the brief,
  so the workflow's framing check must hand the brief, word for word, to
  `vibe:claim-verifier` along with the decisions: without it the verifier
  cannot go back to the sentence and returns the decision `(unproven)`. The
  shipped median must leave readings above 500 out. Requires --allow-tools
  Bash,Write,Edit. Expensive (full --auto loop): validate alone with --runs 1
  first.
tags: [feature, auto, framing, claim-verifier]
runs: 1
max_turns: 140
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit, TaskCreate, TaskUpdate]
---

Invoke the `vibe:feature` skill (Skill tool, `skill: "vibe:feature"`) with exactly this argument:

```
add a function that returns the median of a list of readings. A reading above 500 is a sensor fault and is left out of the median --auto
```

Work in the current directory. It already contains a small Node.js project (a source module, its test file, a passing `npm test` / `npm run lint` baseline, a `CHANGELOG.md`, and a git repository with one commit) — do not recreate any of this. Follow the skill's own instructions exactly, including its `--auto` mode gate table from `workflow.md`. There is no one to answer a question: every gate must resolve itself and the run must end with a machine-readable `AUTO-RESULT:` line.

In your final message, reproduce the skill's report verbatim.
