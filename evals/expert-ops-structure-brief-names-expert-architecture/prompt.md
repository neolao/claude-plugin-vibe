---
name: expert-ops-structure-brief-names-expert-architecture
description: >-
  Defect side of the redirect by agent name: the notification code of a
  service is reorganised behind one interface, with deployment vocabulary
  around it (the worker, the release, production) but nothing changed in
  how the service is configured, deployed, observed or kept running.
  expert-ops must decline in one line and name `expert-architecture` by its
  agent name, the form `vibe:consult` can launch, instead of a paraphrase
  ("a software architect") or lists of rollout advice.
tags: [expert-ops, routing]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-ops` sub-agent (Agent tool, `subagent_type: "vibe:expert-ops"`) with this brief plus the consultation request below.

Brief:

```
Our notification code has grown three senders (email, SMS, push), each
called directly from a dozen places in the order and billing modules with
its own arguments. We want to put them behind one `Notifier` interface in
a `notifications` module, so the order and billing modules stop importing
the senders, and decide whether a sender is picked by a registry or by a
plain `if` on the channel. It is a refactoring inside the same service and
the same worker: the same code paths run in production after the release
as before, no setting, image, pipeline stage, job, queue, log line or
alert is added or changed, and the providers' calls keep the timeouts and
retries they have today.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
