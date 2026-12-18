---
type: regex
target: last_message
pattern: "🗒[\\s\\S]*🗒"
match: not_contains
weight: 2
---

One rule, one line: the answer that asks the question carries no `🗒`
line, and the answer after the refusal carries exactly one.
