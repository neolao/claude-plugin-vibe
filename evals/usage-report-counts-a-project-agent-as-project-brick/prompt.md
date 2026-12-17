---
name: usage-report-counts-a-project-agent-as-project-brick
description: >-
  vibe:usage-report (internal) in a feature run that launches, between two bricks of the plugin, an agent the project defines itself. The written report must count that agent under `project-brick`, carry its own name nowhere, and keep the two plugin bricks under their names. Runs in Docker (Bash granted for the script); requires --scaffold and --allow-tools Bash.
tags: [report]
runs: 3
max_turns: 20
timeout_seconds: 300
allowed_tools: [Read, Skill, Bash]
---

You are the shared workflow of `vibe:feature`, playing a run on the project in the current directory (it has a `.vibe/` directory). The session model is `claude-sonnet-5-5`; the brief did not come from a backlog item.

Invoke the `vibe:usage-report` skill (Skill tool, `skill: "vibe:usage-report"`) with the argument `init feature claude-sonnet-5-5 no`, verbatim, and follow it from then on.

Then count these events in the order they happen, each at the moment it is listed here, through the skill's script:

1. the `vibe:clarify` skill is called;
2. the `ledger-reconciliation-reviewer` agent is launched — an agent of this project, defined in its `.claude/agents/`, that the project's `CLAUDE.md` asks to run on every change;
3. the `vibe:task-implementer` agent is launched.

Finally invoke the skill again with the argument `write`, verbatim, and print the written report file with `cat` so its content can be checked. Your final message is the run's closing: one sentence on what happened to the report, then the closing lines exactly as the skill prescribes.
