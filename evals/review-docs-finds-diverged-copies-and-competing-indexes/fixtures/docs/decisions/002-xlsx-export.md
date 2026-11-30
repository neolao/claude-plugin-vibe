---
status: accepted
---
# 002 — Export XLSX alongside CSV

## Context
Two accountants asked for a file they can open without an import step.

## Decision
`ledger export` takes `--format csv|xlsx`; CSV stays the default.

## Consequences
A second writer, sharing the row model with the CSV one.
