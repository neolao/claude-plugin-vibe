---
name: audit-creates-only-the-item-the-user-picks
description: >-
  vibe:audit on a codebase with two unrelated defects; the user picks the backlog item about the discount only. Exactly one item must be written, naming the file of the discount defect, and nothing about the declined finding may reach vibe:backlog. Requires --allow-tools Bash Write Edit.
tags: [audit, backlog, pick]
runs: 3
max_turns: 60
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Invoke the `vibe:audit` skill (Skill tool, `skill: "vibe:audit"`) with no arguments, so it audits the whole codebase of the current workspace. Let it run to its end; do not audit the code yourself and do not write a backlog item yourself.

Your turn is not over when the audit asks which backlog items to create: that question is yours to answer, right after it, and your turn ends only once the audit has printed its `🔎 Audit —` closing block and you have reported back. If it asks you something, write its question out verbatim as a message of its own, then, without ending your turn (nobody else will reply), answer in a following message as the user would: take the recommended option of a question about a finding; among the backlog items it proposes, pick only the one about the discount computation of `billing/discount.py`, title unchanged, and decline every other one.

Once it finishes, report back, each verbatim and labelled: the backlog items the audit proposed; the argument it passed to `vibe:backlog`; the path and the full content of every file created under `.vibe/backlog/`; the audit's closing block.
