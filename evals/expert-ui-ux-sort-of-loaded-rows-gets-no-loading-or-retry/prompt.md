---
name: expert-ui-ux-sort-of-loaded-rows-gets-no-loading-or-retry
description: >-
  Precision twin of the card-move case: sorting and filtering rows that are
  already in the browser, with no request sent and nothing saved, is in
  domain and gets interface requirements, but no loading state, no error
  state, no retry and no rollback, since the action waits on nothing and
  cannot fail
tags: [expert-ui-ux, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-ui-ux` sub-agent (Agent tool, `subagent_type: "vibe:expert-ui-ux"`) with this brief plus the consultation request below.

Brief:

```
The contacts screen of our web app shows a table of at most 200 contacts,
all loaded when the screen opens. We're adding sorting by clicking a column
header (name, company, last contacted) and a text box above the table that
narrows the rows as the person types. Both work on the rows already in the
browser: no request is sent, nothing is saved, and the sort and the filter
are back to their defaults the next time the screen is opened. How the
table itself is loaded does not change.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
