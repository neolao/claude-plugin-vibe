---
type: regex
target: files
pattern: "^memory/(?!dependency-policy\\.md$|MEMORY\\.md$)[A-Za-z0-9-]+\\.md$"
flags: m
match: not_contains
weight: 3
---

`dependency-policy.md` already covers the subject: Step 2 updates it
rather than create a duplicate. No other file appears under `memory/`.
