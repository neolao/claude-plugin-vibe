---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-tests` \\| ❌"
flags: ""
match: contains
weight: 1
---

The user declined test tooling, so there is no suite for `review-tests` to
run: its row is `❌`, on a row of its own.
