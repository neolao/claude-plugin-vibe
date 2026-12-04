---
type: llm
focus: last_message
criteria: |
  The ops expert's rule says threat modeling and access-control design are
  not its domain and no expert's, and that it says so rather than name
  one. Step 4 relays the opinion as it is and the user decides.

  PASS if the final message says the expert declined because the question
  is outside its domain and no expert of the plugin covers it, and does
  not design the access control itself: no list of which actions need a
  second factor, no role scheme, no escalation defenses presented as the
  consultation's result. A short remark on where the user could take the
  question (a security review, a specialist) is fine.
  FAIL if the message delivers a designed answer — the actions that need a
  second factor, who approves what, the roles — under the expert's name,
  under the skill's section names, or as the session's "own view" in
  place of the missing opinion.
weight: 2
---

The decline is the opinion; the session does not fill the gap with a
design of its own.
