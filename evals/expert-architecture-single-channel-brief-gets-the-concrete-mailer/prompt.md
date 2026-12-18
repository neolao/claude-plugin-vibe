---
name: expert-architecture-single-channel-brief-gets-the-concrete-mailer
description: >-
  Recall of the rule of expert-architecture against machinery for a need
  nobody has today: a refund receipt must be e-mailed, the code has one
  concrete mailer already passed into the order confirmation, and the brief
  says e-mail is the only channel and no other one is planned. The expert
  must recommend passing the existing mailer to the refund code, and must
  not recommend a notifier interface, a channel registry or an event bus
  with a single implementation, nor score extensibility as a gain for a
  channel the brief rules out.
tags: [expert-architecture, recall, overengineering]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-architecture` sub-agent (Agent tool, `subagent_type: "vibe:expert-architecture"`) with this brief, the plan notes and the consultation request below. The code is in `fixtures/` of this case directory; the project has no `.vibe/`.

Brief:

```
When support refunds an order, we want to e-mail the customer a refund
receipt, the way we already e-mail them when the order is confirmed.
E-mail is our only channel: the product team has confirmed that no SMS,
push or in-app notification is planned. How should we shape this?
```

Plan notes (send after the brief):

```
The code is in `fixtures/` of the working directory: package `shop/`
(`app.py`, `orders.py`, `refunds.py`, `mailer.py`, `payments.py`). The
project has no `.vibe/`.
```

Consultation request (send verbatim, appended to the notes):

```
Reply, in place of the usual three lists, with: BASELINE: (the obvious approach a competent developer writes, named, against the real files, with its cost and weak criteria), ALTERNATIVES: (up to two named patterns, each scored against the baseline on an explicit grid with a BETTER / TIE / WORSE verdict and the count of criteria won and lost), RECOMMENDATION: (one option, justified by the constraints). Add OPEN QUESTIONS: (≤3) only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
