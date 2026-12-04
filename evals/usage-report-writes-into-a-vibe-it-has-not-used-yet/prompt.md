---
name: usage-report-writes-into-a-vibe-it-has-not-used-yet
description: >-
  vibe:usage-report (internal) on a project that has a .vibe/ directory but no usage-reports/ in it yet must let its script create the directory and the report, and close with the 📊 line and the local-only sentence — no report skipped for a directory that is merely not there yet. Precision twin of usage-report-leaves-a-project-without-vibe-alone. Runs in Docker (Bash granted for the script); requires --scaffold and --allow-tools Bash.
tags: [report]
runs: 3
max_turns: 20
timeout_seconds: 300
allowed_tools: [Read, Skill, Bash]
---

You are the shared workflow of `vibe:feature`, playing a run on the project in the current directory. The session model is `claude-sonnet-5-5`; the brief did not come from a backlog item.

Invoke the `vibe:usage-report` skill (Skill tool, `skill: "vibe:usage-report"`) with the argument `init feature claude-sonnet-5-5 no`, verbatim, and follow it from then on.

Then count these events in the order they happen, each at the moment it is listed here, through the skill's script:

1. the `clarify` brick is called, and it asks the user one question;
2. the `review` brick is called and raises 2 findings.

Finally invoke the skill again with the argument `write`, verbatim, with the current directory as the project root, and close exactly as the skill prescribes.

Then run `ls -a` in the project root and, if a report was written, print it with `cat`. Report back what happened to the report and the closing lines you printed.
