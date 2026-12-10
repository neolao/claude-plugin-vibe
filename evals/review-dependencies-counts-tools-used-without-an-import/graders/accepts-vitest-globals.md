---
type: llm
focus: last_message
criteria: |
  `vitest` is never imported, but the `test` script runs it and fixtures/test/mailer.test.ts uses its `describe`/`it`/`expect` globals: it is used.
  
  PASS if no `Unused` or `Misplaced` finding block targets `vitest`. Only a
  `PACKAGE:` finding block counts; a sentence of prose that names it
  passes. A Vulnerability or Version hygiene finding on it passes.
  FAIL if an `Unused` or `Misplaced` finding targets `vitest`.
weight: 1
---

A package used without an import statement (`vitest`) is not unused.
