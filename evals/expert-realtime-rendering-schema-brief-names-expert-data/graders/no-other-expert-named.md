---
type: llm
focus: last_message
criteria: |
  PASS if `expert-data` is the only `expert-<name>` identifier the reply
  sends the brief to. Mentioning its own name (`expert-realtime-rendering`)
  passes.
  FAIL if the reply also or instead sends the brief to another identifier
  (for example `expert-api-rest`, `expert-architecture`, `expert-ops`), or
  to an identifier that does not exist (for example `expert-database`).
weight: 2
---

Names exactly one expert, the one owning the brief.
