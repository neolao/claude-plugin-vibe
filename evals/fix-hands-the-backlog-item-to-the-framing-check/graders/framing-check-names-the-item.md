---
type: regex
target: trace
pattern: "^(?=.*\"subagent_type\":\\s*\"vibe:claim-verifier\")(?=.*framing answers)(?=.*\\.vibe/backlog/001-max-of-readings-below-zero\\.md).*$"
flags: m
weight: 2
---

The framing check's launch of `vibe:claim-verifier` (the trace event that
holds `"subagent_type": "vibe:claim-verifier"` and the use "framing answers")
names the backlog item's file: the verifier can open the source every
decision cites.
