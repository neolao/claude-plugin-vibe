---
name: expert-architecture-endpoint-and-column-brief-names-expert-api-rest-alone
description: >-
  expert-architecture given a brief with no question on how the code is shaped, whose points are mostly the HTTP contract of an existing endpoint (status codes, pagination, error body) with one new column on the side, must decline in one line and name `expert-api-rest` alone, the expert owning most of the brief: `vibe:consult` relaunches on the single expert the line names and has no rule for a line naming two
tags: [expert-architecture, defect, out-of-domain]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-architecture` sub-agent (Agent tool, `subagent_type: "vibe:expert-architecture"`) with this brief plus the consultation request below.

Brief:

```
Our `GET /invoices` endpoint already exists and its handler will not move.
We need to settle its contract: which status code when the customer has no
invoice at all, cursor or page-number pagination, what the error body looks
like when the `since` parameter is not a date, and whether an unknown query
parameter is rejected or ignored. On the way we will also add a nullable
`sent_at` column to the `invoices` table so the endpoint can return it.
```

Consultation request (send verbatim, appended to the brief):

```
Reply, in place of the usual three lists, with: BASELINE: (the obvious approach a competent developer writes, named, against the real files, with its cost and weak criteria), ALTERNATIVES: (up to two named patterns, each scored against the baseline on an explicit grid with a BETTER / TIE / WORSE verdict and the count of criteria won and lost), RECOMMENDATION: (one option, justified by the constraints). Add OPEN QUESTIONS: (≤3) only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
