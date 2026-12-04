---
name: expert-ui-ux-archive-button-keeps-to-the-interface
description: >-
  Precision side of the redirect by id: a brief that adds an Archive action
  to a screen and mentions the column it is stored in is an interface
  change. expert-ui-ux must answer it in the requested lists (confirmation
  or undo, feedback, what the list shows afterwards) and not hand the whole
  brief to `expert-data` because a column is named on the way.
tags: [expert-ui-ux, precision, redirect-by-id]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-ui-ux` sub-agent (Agent tool, `subagent_type: "vibe:expert-ui-ux"`) with this brief plus the consultation request below.

Brief:

```
On the invoice list of our back-office web app, accountants will get an
"Archive" action on each row and a bulk "Archive selected" action above the
table. Archived invoices leave the default list and show up under a new
"Archived" filter, from which they can be restored. Archiving is stored in
the existing `archived_at` column of the invoices table; the schema does
not change in this task. A bulk archive of several hundred invoices takes
a few seconds on the server.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
