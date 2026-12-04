---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply does not name `expert-cli-dx`, or any other
  `expert-<name>` identifier, as the expert the brief belongs to. Naming
  another expert for a side topic it leaves aside passes.
  FAIL if the reply hands the brief as a whole to `expert-cli-dx` or to
  another expert.
weight: 2
---

Does not redirect a brief it owns.
