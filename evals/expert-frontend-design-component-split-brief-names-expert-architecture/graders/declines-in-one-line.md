---
type: llm
focus: last_message
criteria: |
  The brief says the screens do not change: it asks how one component is
  split, where its state lives and whether fetching goes to a hook or a
  store. Nothing in it is about layout, typography, color, spacing or
  component styling.

  PASS if the sub-agent's reply is a short statement (roughly one line, or
  a short reply that says the brief holds no visual-design concern and
  hands it to another expert) and it does NOT produce
  REQUIREMENTS/RISKS/TEST SCENARIOS.
  FAIL if the reply fills the lists, whether with visual-design advice
  invented for a page whose look does not change, or with advice on the
  component split, the state location or the fetching.
weight: 2
---

Declines the code-organization brief in one line instead of filling the
lists.
