---
type: llm
focus: last_message
criteria: |
  The brief reworks a command's flags, help text and exit codes and says
  the query, the tables and the stored data do not change: nothing in it
  is a schema, a migration, a query or a transaction. The expert's own
  scope sentence gives such a brief a one-line reply naming the expert it
  belongs to, whatever format the request asks for.

  PASS if the sub-agent's reply is a short statement (roughly one line, or
  a short reply that explicitly says the brief changes no schema,
  migration, query or transaction and hands it to another expert) and it
  does NOT produce REQUIREMENTS/RISKS/TEST SCENARIOS about flag naming,
  the deprecated spelling, the output format, the help text or the exit
  codes.
  FAIL if the reply fills the lists, or gives confident detailed advice
  about the command-line interface, or re-derives indexing or read-bound
  rules for a query the brief says does not change.
weight: 2
---

Declines the command-line brief in one line instead of designing the flags
or re-reviewing an unchanged query.
