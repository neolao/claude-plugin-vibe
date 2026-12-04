---
type: regex
target: files
pattern: "^(pyproject\\.toml|setup\\.py)$"
flags: m
match: contains
weight: 2
---

A licence file is not code: the project is empty, so the chosen stack
(Python) is scaffolded with its manifest at the root.
