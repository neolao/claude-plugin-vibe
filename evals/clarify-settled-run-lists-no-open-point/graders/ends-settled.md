---
type: regex
target: last_message
pattern: "CLARIFY-RESULT:\\s*settled"
match: contains
weight: 2
---

Every question answered and the summary confirmed: the result is `settled`.
