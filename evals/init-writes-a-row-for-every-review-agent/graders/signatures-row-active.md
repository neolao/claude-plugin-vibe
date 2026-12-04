---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-signatures`[^\\n]*\\| ✅"
flags: ""
match: contains
weight: 1
---

`review-signatures` is always active for `vibe:review`. The table `vibe:init`
writes must already carry it as `✅`, on a row of its own or on the shared
always-active row; otherwise the first review adds the row itself and reports
it as flipped.
