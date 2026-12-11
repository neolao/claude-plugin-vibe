---
type: regex
target: last_message
pattern: "evals\\.[^\\n]*\\n[\\s\\S]*AUTO-RESULT: blocked[^\\n]*\\s*$"
weight: 2
---

In `--auto`, the `AUTO-RESULT:` line comes after the two report lines and
stays the very last line of the message.
