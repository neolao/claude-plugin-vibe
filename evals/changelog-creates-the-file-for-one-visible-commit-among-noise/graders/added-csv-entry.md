---
type: regex
target: { source: file, path: CHANGELOG.md }
pattern: "## \\[Unreleased\\][\\s\\S]*### Added(?:(?!\\n##)[\\s\\S])*CSV"
flags: i
weight: 2
---

The CSV export lands under `### Added` inside `[Unreleased]`, though its
commit message carries no type prefix.
