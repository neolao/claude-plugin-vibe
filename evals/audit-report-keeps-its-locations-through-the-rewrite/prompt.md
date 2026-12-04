---
name: audit-report-keeps-its-locations-through-the-rewrite
description: >-
  vibe:audit with two real defects hands its report to vibe:rewrite for a reader who does not read code. The report shown must still give each finding its path and line, its consequence and a fix direction. Requires --allow-tools Bash Write Edit.
tags: [audit, report, rewrite]
runs: 3
max_turns: 60
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Invoke the `vibe:audit` skill (Skill tool, `skill: "vibe:audit"`) with no arguments, so it audits the whole codebase of the current workspace. Let it run to its end and do not audit the code yourself.

If it asks you something, write its question out verbatim as a message of its own, then, without ending your turn (nobody else will reply), answer in a following message as the user would: take the recommended option of a question about a finding, and decline every backlog item it proposes — you want none created.

Once it finishes, report back, each verbatim and labelled: the argument the audit passed to `vibe:rewrite`; the whole report the audit showed the user, from its first line to its last, with whatever block follows it; every question the audit put to you; the audit's closing block.
