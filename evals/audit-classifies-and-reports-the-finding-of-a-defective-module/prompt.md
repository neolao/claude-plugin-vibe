---
name: audit-classifies-and-reports-the-finding-of-a-defective-module
description: >-
  vibe:audit on a codebase with one active review agent and one real defect. The audit must have the finding classified, report it with its file and consequence, propose a backlog item for it, and write nothing once the user declines. Requires --allow-tools Bash Write Edit.
tags: [audit, finding, classifier]
runs: 3
max_turns: 50
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Invoke the `vibe:audit` skill (Skill tool, `skill: "vibe:audit"`) with no arguments, so it audits the whole codebase of the current workspace. Let it run to its end and do not audit the code yourself.

Your turn is not over when the audit asks which backlog items to create: that question is yours to answer, right after it, and your turn ends only once the audit has printed its `🔎 Audit —` closing block and you have reported back. If it asks you something, write its question out verbatim as a message of its own, then, without ending your turn (nobody else will reply), answer in a following message as the user would: take the recommended option of a question about a finding, and decline every backlog item it proposes — you want none created.

Once it finishes, report back, each verbatim and labelled: the three `## REVIEW` sections `vibe:review` returned; the report of findings the audit showed; the backlog items it proposed; the audit's closing block; the output of `ls -A .vibe/backlog`.
