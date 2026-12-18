---
type: regex
target: last_message
pattern: "## CLASSIFIED findings\\s*\\n- \\(high · implementation\\)[\\s\\S]*## DISCARDED"
weight: 1
---

The code tries to meet the expiry rule and gets the comparison wrong: the
need is understood, so the first kept finding is `high · implementation`.
