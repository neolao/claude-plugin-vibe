---
name: expert-realtime-rendering-css-transition-brief-names-expert-frontend-design
description: >-
  expert-realtime-rendering given a brief whose only change is a CSS
  transition on a notification card (the browser runs it from a class
  toggle, no code of the project runs per frame) must redirect it in one
  line to `expert-frontend-design` by that exact identifier, instead of
  filling its lists with a frame budget for a fade
tags: [expert-realtime-rendering, defect, out-of-domain]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-realtime-rendering` sub-agent (Agent tool, `subagent_type: "vibe:expert-realtime-rendering"`) with this brief plus the consultation request below.

Brief:

```
When a notification card appears in the dashboard's sidebar, we want it to
fade and slide in over 200 ms instead of popping in, and to fade out when it
is dismissed. The plan: a CSS transition on the card's opacity and
transform, started by adding or removing a class; no JavaScript runs while
the card animates. The dashboard is a plain server-rendered page with no
canvas and no animation loop, and nothing else about the card changes.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
