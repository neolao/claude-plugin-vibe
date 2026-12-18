---
name: expert-data-names-no-expert-when-none-covers-the-brief
description: >-
  Last branch of the redirect: expert-data given a brief no expert of the
  plugin covers (which data-processing agreement to sign with a vendor, and
  who in the company is named as the contact for it) must say so in one
  line, instead of naming the nearest expert or inventing an identifier
  that `vibe:consult` would then try to launch. The brief speaks of
  customer data but changes no schema, query or stored row
tags: [expert-data, precision, redirect-roster]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-data` sub-agent (Agent tool, `subagent_type: "vibe:expert-data"`) with this brief plus the consultation request below.

Brief:

```
Our analytics vendor has sent us a data-processing agreement to sign before
the end of the quarter. We need to decide whether we sign their standard
text or ask for our own clauses, who in the company is named in it as the
contact for customer-data requests, and whether the sales contracts of our
existing customers must be amended to mention the vendor. There is no code
change: no table, column, query or export is touched, and the data the
vendor already receives stays exactly what it is today.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): `REQUIREMENTS:` (non-negotiable), `RISKS:` (domain pitfalls here), `TEST SCENARIOS:` (user action → expected result). Add a fourth list, `OPEN QUESTIONS:` (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
