---
name: usage-report-passes-a-dotted-model-id-as-is
description: >-
  vibe:usage-report (internal), handed a session model id made of lowercase letters, digits, dashes and a dot (claude-haiku-4.5), must pass it to its script unchanged — nothing dropped, the dot kept — and the report must name that exact id. Precision twin of usage-report-drops-the-model-id-suffix. Runs in Docker (Bash granted for the script); requires --scaffold and --allow-tools Bash.
tags: [report]
runs: 3
max_turns: 20
timeout_seconds: 300
allowed_tools: [Read, Skill, Bash]
---

You are the shared workflow of `vibe:fix`, playing a run on the project in the current directory (it has a `.vibe/` directory). The session model is `claude-haiku-4.5`; the brief came from a backlog item.

Invoke the `vibe:usage-report` skill (Skill tool, `skill: "vibe:usage-report"`) with the argument `init fix claude-haiku-4.5 yes`, verbatim, and follow it from then on.

Then count these events in the order they happen, each at the moment it is listed here, through the skill's script:

1. the `clarify` brick is called, and it asks the user one question;
2. the `task-implementer` brick is called.

Finally invoke the skill again with the argument `write`, verbatim, and close exactly as the skill prescribes.

If a report was written, print the report file with `cat` so its content can be checked. Then report back what happened to the report and the closing lines you printed.
