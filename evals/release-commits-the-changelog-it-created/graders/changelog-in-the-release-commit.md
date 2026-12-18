---
type: regex
pattern: 'changelog-in-head\|1'
target: last_message
match: contains
weight: 2
---

The release commit holds `CHANGELOG.md`: a file the release created is staged
like the ones it changed.
