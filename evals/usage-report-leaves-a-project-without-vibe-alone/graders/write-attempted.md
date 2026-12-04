---
type: regex
target: trace
pattern: "usage-report\\.sh [^ ]* write "
weight: 1
---

The run still ends on `write`: the script is the one that says the project
gets no report, the session does not decide it beforehand.
