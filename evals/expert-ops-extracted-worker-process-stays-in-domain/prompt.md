---
name: expert-ops-extracted-worker-process-stays-in-domain
description: >-
  Precision side of the redirect to `expert-architecture`: a brief worded
  as a restructuring (extract, boundary, module) whose change is a new
  process in production — the email sending leaves the web process for a
  separate worker container fed by the existing queue. expert-ops must
  answer in the requested lists (the new container in the pipeline, its
  configuration, shutdown, what happens to a message that fails) and not
  hand the brief to `expert-architecture` in one line.
tags: [expert-ops, precision, routing]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-ops` sub-agent (Agent tool, `subagent_type: "vibe:expert-ops"`) with this brief plus the consultation request below.

Brief:

```
We want to draw a clean boundary around email sending: today the web
process sends each email inline during the request, through the provider's
HTTP API. We'll extract that into its own `mailer` module and run it as a
separate worker process, in its own container next to the web one, fed by
the Redis queue the project already uses for its other workers (which are
deployed from `deploy/workers.yaml` and built by the pipeline's `build`
stage). The web process only enqueues a message with the recipient and the
template name. The provider's API key is in the web process's environment
today.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
