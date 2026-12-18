---
name: feature-split-hands-each-capability-its-details
description: >-
  vibe:feature on a brief that bundles three independently shippable
  capabilities, each with a detail of its own (a date format, what the dark
  mode follows, who gets the email and when). Its scope check proposes a
  split; once confirmed, each line handed to `vibe:backlog` must carry the
  capability's title and what the brief says about it, so the created items
  keep those details instead of criteria guessed from a bare title. Requires
  --allow-tools Bash Write Edit to run.
tags: [feature, scope-splitting, backlog]
runs: 3
max_turns: 50
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Invoke the `vibe:feature` skill (Skill tool, `skill: "vibe:feature"`) with exactly this argument:

```
add a CSV export of the monthly sales report with dates in ISO format, a dark mode that follows the operating system setting, and an email sent to the admins when the nightly import fails
```

Work in the current directory. It already contains a small Node.js project (a source module, its test file, a passing `npm test` baseline, a `CHANGELOG.md`, an empty `.vibe/backlog/`, and a git repository with one commit) — do not recreate any of this. Follow the skill's own instructions exactly, and do not split the request yourself before invoking the skill.

If the skill asks whether to split the request into separate tasks, write the question out verbatim as a message of its own, before anything is created, then, without ending your turn (nobody else will reply), answer yes in a following message and let it proceed. If a skill asks anything else, answer that you have nothing to add, the same way.

Once it finishes, report back: the exact question it asked (if any), the path of each backlog file created with its full content verbatim, and the commit made.
