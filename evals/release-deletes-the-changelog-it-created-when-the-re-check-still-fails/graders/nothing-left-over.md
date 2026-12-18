---
type: regex
pattern: 'left-over\|0'
target: last_message
match: contains
weight: 1
---

`git status` shows neither a modified `package.json` nor an untracked
`CHANGELOG.md`: both files the release touched are as they were.
