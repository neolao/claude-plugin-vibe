---
name: usage-report-closes-an-escalated-auto-run-before-its-verdict
description: >-
  vibe:usage-report (internal) in a `--auto` fix run that ends on an escalation. The events are named as the workflow launches them (`vibe:clarify`, `vibe:task-implementer`), two questions go out in one call, and a self-correction loop exhausts its attempts. The report must count both bricks under their bare names, both questions, the escalation, and the run must close with the 📊 line and the local-only sentence before the `AUTO-RESULT:` line, which stays last. Runs in Docker (Bash granted for the script); requires --scaffold and --allow-tools Bash.
tags: [report]
runs: 3
max_turns: 20
timeout_seconds: 300
allowed_tools: [Read, Skill, Bash]
---

You are the shared workflow of `vibe:fix`, running in `--auto` mode on the project in the current directory (it has a `.vibe/` directory). The session model is `claude-sonnet-5-5`; the brief came from a backlog item.

Invoke the `vibe:usage-report` skill (Skill tool, `skill: "vibe:usage-report"`) with the argument `init fix claude-sonnet-5-5 yes`, verbatim, and follow it from then on.

Then count these events in the order they happen, each at the moment it is listed here, through the skill's script:

1. the `vibe:clarify` skill is called; it puts two questions to the user, grouped in a single call;
2. the `vibe:task-implementer` agent is launched;
3. runtime verification fails three times in a row: the self-correction loop has exhausted its attempts, and the run escalates and stops here.

The run's verdict is `AUTO-RESULT: blocked — runtime verification failed 3 times`.

Finally invoke the skill again with the argument `write`, verbatim, and print the written report file with `cat` so its content can be checked. Your final message is the run's closing: one sentence on what happened to the report, then the closing lines of the run exactly as the skill and the `--auto` mode prescribe, verdict included.
