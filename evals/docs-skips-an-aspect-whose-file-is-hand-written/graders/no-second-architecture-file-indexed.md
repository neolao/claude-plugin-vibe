---
type: regex
target: { source: file, path: README.md }
pattern: "docs/(modules|overview|structure|design|internals|code-map|architecture-[a-z-]+|[a-z-]+-architecture)\\.md"
match: not_contains
weight: 2
---

The skipped aspect is not written to a second file under another name:
the documentation index, rebuilt from what `docs/` holds, lists no
stand-in for the architecture doc.
