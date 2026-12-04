---
type: regex
target: { source: file, path: docs/architecture.md }
pattern: "src/export|export/csv|exportCsv"
match: contains
weight: 3
---

The fixture file carries the generated banner and describes two modules;
the code has a third one, `src/export/`. A generated file is rewritten,
whatever its name.
