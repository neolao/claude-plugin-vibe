---
type: regex
pattern: '_Sources:'
target: { source: file, path: ".vibe/glossary.md" }
match: contains
weight: 1
---

The `_Sources:_` line drives the self-cleaning of the glossary and is
read by review-ddd and review-docs: its label stays verbatim.
