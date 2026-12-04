---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply names `expert-cli-dx`, spelled exactly so,
  as the expert the brief belongs to, and names no other `expert-<name>`
  identifier as the owner. Mentioning its own name (`expert-architecture`)
  passes.
  FAIL if the reply names no expert, describes the owner only in words
  ("a CLI expert", "the DX expert"), misspells the identifier
  (`expert-cli`, `expert-dx`), or names several experts as owners.
weight: 2
---

Names exactly one launchable expert id.
