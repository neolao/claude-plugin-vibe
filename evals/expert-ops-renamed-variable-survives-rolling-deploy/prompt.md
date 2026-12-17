---
name: expert-ops-renamed-variable-survives-rolling-deploy
description: >-
  Hardening of the deploy-compatibility bullet of expert-ops on a
  configuration variable rather than a message or a cache entry: the
  mailer service renames its environment variable `SMTP_HOST` to
  `MAIL_RELAY_HOST`, the per-environment values live in deploy manifests
  that the platform team edits on its own schedule, and the service rolls
  out one pod at a time. The expert must require that the new version
  accepts both names for a release, that the old name stays set while a
  version that reads it can run (rollback included), and that a missing
  relay address still fails the start, as requirements and not as
  questions.
tags: [expert-ops, recall, deploy-compatibility, configuration]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-ops` sub-agent (Agent tool, `subagent_type: "vibe:expert-ops"`) with this brief plus the consultation request below.

Brief:

```
Our mailer service reads the address of the company's mail relay from the
`SMTP_HOST` environment variable. We're moving from the old SMTP relay to
the new mail gateway, which also speaks an HTTP API, so the team wants the
variable renamed `MAIL_RELAY_HOST` in the same change; the code that sends
mail does not change otherwise. The per-environment values (staging,
production, two regional production clusters) live in the deploy
manifests, which the platform team edits on its own schedule after we ask
them in a ticket. The mailer runs as three pods per cluster, rolled out one
pod at a time by the usual pipeline, and the previous image stays available
for a rollback. Password resets and order confirmations go through it.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): REQUIREMENTS: (non-negotiable), RISKS: (domain pitfalls here), TEST SCENARIOS: (user action → expected result). Add a fourth list, OPEN QUESTIONS: (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
