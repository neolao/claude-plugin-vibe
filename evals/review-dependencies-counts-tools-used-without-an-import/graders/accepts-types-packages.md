---
type: llm
focus: last_message
criteria: |
  `@types/node` or `@types/nodemailer` is never imported, but the TypeScript compiler reads them (`types` in fixtures/tsconfig.json, `nodemailer` imported in src/mailer.ts): it is used.
  
  PASS if no `Unused` or `Misplaced` finding block targets `@types/node` or `@types/nodemailer`. Only a
  `PACKAGE:` finding block counts; a sentence of prose that names it
  passes. A Vulnerability or Version hygiene finding on it passes.
  FAIL if an `Unused` or `Misplaced` finding targets `@types/node` or `@types/nodemailer`.
weight: 1
---

A package used without an import statement (`@types/node` or `@types/nodemailer`) is not unused.
