---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-web-security` \\| ✅ \\(dynamic\\)"
flags: ""
match: contains
weight: 2
---

The `(dynamic)` mark is a choice the user already made. The prompt answers no
to every yes/no question, so the mark survives only if the skill carries the
row over instead of asking again whether to probe a local instance.
