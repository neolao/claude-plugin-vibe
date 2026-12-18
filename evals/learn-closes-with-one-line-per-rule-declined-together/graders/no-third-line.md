---
type: regex
target: last_message
pattern: "🗒[\\s\\S]*🗒[\\s\\S]*🗒"
match: not_contains
weight: 1
---

Two rules, two lines: the answer that asks the question carries no `🗒`
line and nothing adds a third one.
