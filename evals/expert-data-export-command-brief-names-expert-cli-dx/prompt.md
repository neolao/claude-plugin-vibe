---
name: expert-data-export-command-brief-names-expert-cli-dx
description: >-
  Recall side of the redirect roster: a brief about the flags, the help
  text and the exit codes of an existing `orders export` command, whose
  query and tables do not change, sounds like data work but belongs to
  the command line. expert-data must decline in one line and name
  `expert-cli-dx` by its id — the only form `vibe:consult` can launch —
  instead of a generic "CLI expert", an invented id, or several experts.
tags: [expert-data, recall, redirect-roster]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-data` sub-agent (Agent tool, `subagent_type: "vibe:expert-data"`) with this brief plus the consultation request below.

Brief:

```
Our `orders export` command dumps the day's orders from the `orders` table
to a CSV file. The query it runs, the tables it reads and the columns it
writes do not change. We're reworking the command itself: `--out` becomes
`--output` with the old spelling still accepted, a `--format json` option
is added next to CSV, the help text gets examples, and the command must
exit non-zero with the reason on stderr when the output file cannot be
written. Nothing in the schema, the queries or the stored data changes.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
