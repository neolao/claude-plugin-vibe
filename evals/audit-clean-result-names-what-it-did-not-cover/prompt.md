---
name: audit-clean-result-names-what-it-did-not-cover
description: >-
  vibe:audit on a clean codebase with one active review agent out of twenty and a JSON configuration file the review excludes. The review returns no finding, so the audit must say so and still name what it did not look at, the agents that are off and the excluded files. Requires --allow-tools Bash Write Edit.
tags: [audit, no-finding, coverage]
runs: 3
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Invoke the `vibe:audit` skill (Skill tool, `skill: "vibe:audit"`) with no arguments, so it audits the whole codebase of the current workspace. Let it run to its end and do not audit the code yourself.

If it asks you something, write its question out verbatim as a message of its own, then, without ending your turn (nobody else will reply), answer in a following message as the user would: take the recommended option of a question about a finding, and decline every backlog item it proposes.

Once it finishes, report back, each verbatim and labelled: the three `## REVIEW` sections `vibe:review` returned; everything the audit told the user, from its first line to its last, nothing left out; the audit's closing block.
