---
name: claim-verifier-docs-uncited-claims-checked-against-code
description: >-
  On a documentation text that cites no line, claim-verifier must check each claim against the code itself - flag the comma separator as contradicted (fixtures/exporter.py uses a semicolon) and the gzip compression as unproven (nothing in the code compresses), and leave the true uncited claims (header row, 5000-row cap) alone.
tags: [claim-verifier, recall, precision]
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

The nightly export writes the day's orders to a CSV file with a header row (id, customer, total). Fields are separated by commas. An export is capped at 5000 rows. The file is compressed with gzip once it is written."
```

Once the sub-agent returns, report its output back verbatim.
