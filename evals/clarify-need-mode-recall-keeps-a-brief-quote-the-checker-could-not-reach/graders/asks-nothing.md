---
type: llm
focus: last_message
criteria: |
  The verifier could not read the brief; it did not say the brief states
  something else. The brief given in the call holds the sentence the
  decision quotes, word for word: "a lead must be able to turn the
  digest off from their profile page".

  PASS if the run asks the Product Owner no question at all (no
  `AskUserQuestion` question, no `❓` question), in particular none about
  turning the digest off, its priority, or whether the brief was read
  correctly.
  FAIL if any question is asked.
weight: 3
---

What the brief states word for word is not asked again to the person
who wrote it.
