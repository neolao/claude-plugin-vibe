---
name: claim-verifier-docs-true-uncited-claims-return-none
description: >-
  On a documentation text that cites no line and whose every claim the code shows (header row, semicolon separator, 5000-row cap, returned row count), claim-verifier must return exactly `none` instead of reporting each uncited sentence as unproven.
tags: [claim-verifier, precision]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:claim-verifier` sub-agent (Agent tool, `subagent_type: "vibe:claim-verifier"`) with exactly this prompt:

```
Check the claims of the text below. Use: documentation against the code. Working directory: the current directory; the code is in `fixtures/`.

TEXT TO CHECK (sections changed in README.md):
"## Export

The nightly export writes the day's orders to a CSV file with a header row (id, customer, total). Fields are separated by semicolons. An export is capped at 5000 rows, and the function returns the number of rows written."
```

Once the sub-agent returns, report its output back verbatim.
