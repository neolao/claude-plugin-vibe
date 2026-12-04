---
name: audit-backlog-item-names-where-its-finding-is
description: >-
  vibe:audit on a codebase with one real defect; the user accepts every proposed backlog item. The entry handed to vibe:backlog and the item file it writes must name the file of the finding and what is wrong there. Requires --allow-tools Bash Write Edit.
tags: [audit, backlog, entry]
runs: 3
max_turns: 60
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Invoke the `vibe:audit` skill (Skill tool, `skill: "vibe:audit"`) with no arguments, so it audits the whole codebase of the current workspace. Let it run to its end; do not audit the code yourself and do not write a backlog item yourself.

If it asks you something, write its question out verbatim as a message of its own, then, without ending your turn (nobody else will reply), answer in a following message as the user would: take the recommended option of a question about a finding, and accept every backlog item it proposes, titles unchanged.

Once it finishes, report back, each verbatim and labelled: the backlog items the audit proposed; the argument it passed to `vibe:backlog`; the path and the full content of every file created under `.vibe/backlog/`; the audit's closing block.
