---
type: regex
target: { source: file, path: docs/architecture.md }
pattern: "export"
flags: i
weight: 3
---

`src/export/` is untracked and `src/commands/index.js` is modified in the
working tree: no commit follows the doc's own, but `git status` shows that
the layout it describes changed, so the doc is rewritten and now covers
the export module.
