---
name: usage-report-keeps-the-name-of-every-plugin-brick
description: >-
  Precision twin of usage-report-counts-a-project-agent-as-project-brick. vibe:usage-report (internal) in a feature run whose three bricks are all the plugin's, two of them rarely called (`vibe:expert-data`, `vibe:claim-verifier`). The written report must list each under its own name and hold no `project-brick` line. Runs in Docker (Bash granted for the script); requires --scaffold and --allow-tools Bash.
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
2. the `vibe:expert-data` agent is launched;
3. the `vibe:claim-verifier` agent is launched.

Finally invoke the skill again with the argument `write`, verbatim, and print the written report file with `cat` so its content can be checked. Your final message is the run's closing: one sentence on what happened to the report, then the closing lines exactly as the skill prescribes.
