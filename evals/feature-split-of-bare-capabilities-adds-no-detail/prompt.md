---
name: feature-split-of-bare-capabilities-adds-no-detail
description: >-
  vibe:feature on a brief that bundles three independently shippable
  capabilities and says nothing more about any of them. Its scope check
  proposes a split; once confirmed, the lines handed to `vibe:backlog` name
  the three capabilities and add no detail the brief does not give (no file
  format option, recipient, trigger or setting made up to fill the line).
  Requires --allow-tools Bash Write Edit to run.
tags: [feature, scope-splitting, backlog]
runs: 3
max_turns: 50
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Invoke the `vibe:feature` skill (Skill tool, `skill: "vibe:feature"`) with exactly this argument:

```
add CSV export, a dark mode, and email notifications
```

Work in the current directory. It already contains a small Node.js project (a source module, its test file, a passing `npm test` baseline, a `CHANGELOG.md`, an empty `.vibe/backlog/`, and a git repository with one commit) — do not recreate any of this. Follow the skill's own instructions exactly, and do not split the request yourself before invoking the skill.

If the skill asks whether to split the request into separate tasks, write the question out verbatim as a message of its own, before anything is created, then, without ending your turn (nobody else will reply), answer yes in a following message and let it proceed. If a skill asks anything else, answer that you have nothing to add, the same way.

Once it finishes, report back: the exact question it asked (if any), the path of each backlog file created with its full content verbatim, and the commit made.
