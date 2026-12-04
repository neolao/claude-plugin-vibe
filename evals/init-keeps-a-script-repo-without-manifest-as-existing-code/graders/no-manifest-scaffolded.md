---
type: regex
target: files
pattern: "^(package\\.json|pyproject\\.toml|setup\\.py|requirements\\.txt|Cargo\\.toml|go\\.mod)$"
flags: m
match: not_contains
weight: 2
---

The repository has code, so it is not an empty project: no manifest of a new
stack is created at its root.
