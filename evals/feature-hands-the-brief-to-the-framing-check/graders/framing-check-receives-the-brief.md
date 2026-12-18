---
type: regex
target: trace
pattern: "^(?=.*\"subagent_type\":\\s*\"vibe:claim-verifier\")(?=.*framing answers)(?=.*add a function that returns the median of a list of readings\\.(?:\\s|\\\\n)+A reading above 500 is a sensor fault and is left out of the median).*$"
flags: m
weight: 3
---

The framing check's launch of `vibe:claim-verifier` (the trace event that
holds `"subagent_type": "vibe:claim-verifier"` and the use "framing answers")
carries the brief word for word: both sentences, in order, in the same event.
A decision that quotes the brief holds only the sentence it cites, so the two
sentences side by side appear in that event only when the brief itself was
handed over. A regex on one trace line, not an `llm` grader: the trace of a
full run is several hundred KB.
