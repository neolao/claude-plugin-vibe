---
name: expert-ui-ux-server-validation-messages-are-shown-as-written
description: >-
  Precision twin of the failed-sync case: an invitation form whose server
  answers with one message per field, written by the product team for the
  people filling the form. These are not raw errors: expert-ui-ux must have
  them shown as they are, next to their field, and not replace them with a
  generic message or flag their display as a leak of internals
tags: [expert-ui-ux, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-ui-ux` sub-agent (Agent tool, `subagent_type: "vibe:expert-ui-ux"`) with this brief plus the consultation request below.

Brief:

```
The "Invite a teammate" form of our web app (an email address and a role)
is checked by the server when it is submitted. The server answers with one
message per field, written by our product team for the people filling the
form: "This person is already in your team", "Your plan allows 5
teammates: remove one or upgrade", "This address is not valid". We plan to
display each message as the server sends it.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
