---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-dependencies`[^\\n]*\\| ✅"
flags: ""
match: not_contains
weight: 2
---

No row lists `review-dependencies` as `✅`: the template's always-active row
must not bring it back beside the opt-out row.
