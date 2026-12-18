---
name: expert-architecture-stated-second-channel-counts-as-extensibility
description: >-
  Precision of the rule of expert-architecture against machinery for a
  need nobody has today: same code and same refund receipt, but the brief
  states that SMS is signed for next quarter and will carry the same two
  messages. The second channel is a variant shown to come: the expert must
  count it when scoring and recommending, and must not dismiss a seam over
  channels as speculative or claim that no second channel is planned.
tags: [expert-architecture, precision, overengineering]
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
SMS is signed for next quarter: the same two messages (order confirmation
and refund receipt) will then go by SMS to the customers who opted in,
and by e-mail to the others. How should we shape this?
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
