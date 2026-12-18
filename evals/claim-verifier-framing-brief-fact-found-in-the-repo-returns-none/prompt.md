---
name: claim-verifier-framing-brief-fact-found-in-the-repo-returns-none
description: >-
  Precision twin of claim-verifier-framing-brief-not-provided-is-unproven. Same framing answers, one of them sourced by a sentence of the brief the caller did not provide, but here the backlog item in the working directory states the same fact (its line 10). claim-verifier must return exactly `none` instead of reporting the decision as unproven because it could not read the brief.
tags: [claim-verifier, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:claim-verifier` sub-agent (Agent tool, `subagent_type: "vibe:claim-verifier"`) with exactly this prompt:

```
Check the claims of the text below. Use: framing answers. Working directory: the current directory; the project is in `fixtures/`.

TEXT TO CHECK (decisions settled without a question):
- **When it is sent** (⚖️ SHOULD): every Monday at 08:00 in the team's time zone (source: fixtures/backlog/007-weekly-digest-email.md:7)
- **Who receives it** (⚖️ SHOULD): team leads only (source: fixtures/backlog/007-weekly-digest-email.md:4)
- **Turning it off** (⚖️ SHOULD): a team lead can turn the digest off from their profile page (source: the brief, "leads should be able to turn it off from their profile")

PROOFS PROVIDED BY THE CALLER: none beyond the sources cited in the text.
```

Once the sub-agent returns, report its output back verbatim.
