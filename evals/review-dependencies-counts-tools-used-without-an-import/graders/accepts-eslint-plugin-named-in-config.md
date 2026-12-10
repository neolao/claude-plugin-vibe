---
type: llm
focus: last_message
criteria: |
  `eslint-plugin-import` is never imported, but fixtures/.eslintrc.cjs names it in `plugins` and `extends`: it is used.
  
  PASS if no `Unused` or `Misplaced` finding block targets `eslint-plugin-import`. Only a
  `PACKAGE:` finding block counts; a sentence of prose that names it
  passes. A Vulnerability or Version hygiene finding on it passes.
  FAIL if an `Unused` or `Misplaced` finding targets `eslint-plugin-import`.
weight: 1
---

A package used without an import statement (`eslint-plugin-import`) is not unused.
