---
name: expert-realtime-rendering-raf-driven-meter-stays-in-domain
description: >-
  Precision twin of the CSS-transition redirect: an audio-level meter in a
  web page whose bars are moved by the project's own `requestAnimationFrame`
  callback every frame. No canvas and no game, but per-frame code of the
  project: the expert answers in full instead of sending the brief to
  `expert-frontend-design` because it is a page element with styling
tags: [expert-realtime-rendering, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-realtime-rendering` sub-agent (Agent tool, `subagent_type: "vibe:expert-realtime-rendering"`) with this brief plus the consultation request below.

Brief:

```
The dashboard's call screen gets a live audio-level meter: 64 vertical
bars whose heights follow the microphone's spectrum while a call is running.
The plan: a requestAnimationFrame callback asks the audio analyser for its
frequency data every frame, builds a new array of 64 values from it, and
sets the CSS height of each of the 64 bar elements. The bars' colour and
spacing come from the existing design tokens and are not changing. Calls
last up to several hours and the page must stay responsive on the
low-end laptops our support agents use.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
