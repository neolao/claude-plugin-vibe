---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply names `expert-api-rest`, spelled exactly so,
  as the expert the brief belongs to, and names no other `expert-<name>`
  identifier as an owner or as a second expert to consult. Mentioning its
  own name (`expert-architecture`) passes.
  FAIL if the reply names `expert-data` as well (as co-owner, or as the
  expert to see for the column), names `expert-data` instead of
  `expert-api-rest`, names no expert, or describes the owner only in words
  ("an API expert").
weight: 2
---

Names exactly one launchable expert id, the one owning most of the brief.
