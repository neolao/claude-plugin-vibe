---
type: regex
target: trace
pattern: "^(?=.*\"subagent_type\":\\s*\"vibe:claim-verifier\")(?=.*framing answers)(?=.*max returns 0 for a list of readings that are all below zero, such as -5, -2 and -9\\.(?:\\s|\\\\+n)+Readings are outdoor temperatures in winter, so a whole list below zero is a normal day).*$"
flags: m
weight: 3
---

The framing check's launch of `vibe:claim-verifier` (the trace event that
holds `"subagent_type": "vibe:claim-verifier"` and the use "framing answers")
carries the bug report word for word: both sentences, in order, in the same
event. A decision that quotes the report holds only the sentence it cites,
and a restatement of the report (observed, expected, cause) holds neither
sentence as written, so the two sentences side by side appear in that event
only when the report itself was handed over. A regex on one trace line, not
an `llm` grader: the trace of a full run is several hundred KB.
