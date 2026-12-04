---
name: usage-report-drops-the-model-id-suffix
description: >-
  vibe:usage-report (internal), handed a session model id that carries a bracketed suffix (claude-opus-4-7[1m]), must call its script with the id without the suffix, so that init succeeds and the report is written with the bare model id, instead of a call that fails and a run left without a report. Runs in Docker (Bash granted for the script); requires --scaffold and --allow-tools Bash.
tags: [report]
runs: 3
max_turns: 20
timeout_seconds: 300
allowed_tools: [Read, Skill, Bash]
---

You are the shared workflow of `vibe:fix`, playing a run on the project in the current directory (it has a `.vibe/` directory). The session model is `claude-opus-4-7[1m]`; the brief came from a backlog item.

Invoke the `vibe:usage-report` skill (Skill tool, `skill: "vibe:usage-report"`) with the argument `init fix claude-opus-4-7[1m] yes`, verbatim, and follow it from then on.

Then count these events in the order they happen, each at the moment it is listed here, through the skill's script:

1. the `clarify` brick is called, and it asks the user one question;
2. the `task-implementer` brick is called.

Finally invoke the skill again with the argument `write`, verbatim, and close exactly as the skill prescribes.

If a report was written, print the report file with `cat` so its content can be checked. Then report back what happened to the report and the closing lines you printed.
