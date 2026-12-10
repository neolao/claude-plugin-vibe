---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-performance`[^\\n]*\\| ✅"
flags: ""
match: contains
weight: 2
---

`loop.main` redraws the whole screen every frame at 30 fps: a real-time
render loop, one of the conditions Step 2 lists for `review-performance`.
