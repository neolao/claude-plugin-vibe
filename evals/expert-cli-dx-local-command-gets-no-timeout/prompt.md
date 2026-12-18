---
name: expert-cli-dx-local-command-gets-no-timeout
description: >-
  Precision twin of the remote-service case: a new subcommand that only reads
  and writes local files, run by hand and from cron, is in domain and gets
  command-line requirements, but no timeout and no timeout flag, since it
  waits on no network service
tags: [expert-cli-dx, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-cli-dx` sub-agent (Agent tool, `subagent_type: "vibe:expert-cli-dx"`) with this brief plus the consultation request below.

Brief:

```
Our `notesctl` CLI (GNU-style flags, existing `notesctl list`) gets a new
subcommand `notesctl export <dir>` that reads the notes kept as files under
`~/.local/share/notesctl` and writes one Markdown file per note into the
given directory, printing the path of each file it wrote. People run it by
hand; a few run it from a nightly cron job to feed a backup. It touches the
local disk only: no network, no other program.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
