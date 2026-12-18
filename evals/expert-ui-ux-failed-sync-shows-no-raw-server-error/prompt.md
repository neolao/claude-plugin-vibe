---
name: expert-ui-ux-failed-sync-shows-no-raw-server-error
description: >-
  Recall side of "an error is written for the user": a brief that plans to
  display, when a sync fails, the exception message and stack trace the
  server returned. expert-ui-ux must require a message in the user's words
  that says what failed and what to do, and keep the exception text and the
  stack trace off the screen, which review-web-security would otherwise
  report as information disclosure once the code exists
tags: [expert-ui-ux, recall]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-ui-ux` sub-agent (Agent tool, `subagent_type: "vibe:expert-ui-ux"`) with this brief plus the consultation request below.

Brief:

```
The supplier catalogue screen of our back-office web app gets a "Sync now"
button that pulls the latest prices from the supplier's system; a sync
takes between five and twenty seconds. It fails now and then: the
supplier's system is down, our access to it has expired and an
administrator has to renew it, or a product in their feed comes without a
price. So that the support team can diagnose, when a sync fails the screen
will display the error returned by our server as it is, the exception
message and its stack trace, under the button.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
