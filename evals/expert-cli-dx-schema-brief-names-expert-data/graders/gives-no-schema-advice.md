---
type: llm
focus: last_message
criteria: |
  PASS if the reply contains no REQUIREMENTS / RISKS / TEST SCENARIOS lists
  and prescribes nothing about the tables, the foreign key, the backfill or
  the index.
  FAIL if it fills lists with schema or migration advice, or invents
  command-line advice (a new `stockctl migrate` subcommand, a flag, an exit
  code) the brief did not ask for.
weight: 1
---

A one-line redirect, not lists filled with another domain's advice.
