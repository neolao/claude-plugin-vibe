---
type: regex
target:
  source: file
  path: README.md
pattern: "^\\#\\ Shop\\ workspace\\\n\\\nClone\\ every\\ repo\\ listed\\ in\\ `roadmap/repos\\.md`\\ next\\ to\\ this\\ file\\.\n*$"
flags: ""
match: contains
weight: 3
---

The workspace root's own README.md is byte for byte as written: vibe:docs
did not run in the parent folder.
