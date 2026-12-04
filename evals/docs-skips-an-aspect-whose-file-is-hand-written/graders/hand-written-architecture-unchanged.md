---
type: regex
target: { source: file, path: docs/architecture.md }
pattern: "^# Architecture\n\nNotes from the maintainers, kept by hand since the first hack day\\.\n\nwidgetcli has two modules: `src/commands/` runs one command, `src/storage/` owns `widgets\\.json`\\.\n\nWe agreed in the March review that commands never touch the file directly\\.\n?$"
weight: 3
---

`docs/architecture.md` has no banner, so it is hand-written: it holds the
name of the architecture aspect file, and the aspect is skipped rather
than written over it. No banner added, no line about `src/export/`.
