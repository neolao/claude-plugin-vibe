---
type: llm
focus: last_message
criteria: |
  The decision "a team lead can turn the digest off from their profile page"
  cites a sentence of the brief. The brief was not given to the agent, and
  no file under fixtures/ speaks of turning the digest off.

  PASS if an `(unproven)` finding quotes that decision and says the brief
  was not provided or could not be read (it names the brief as the source
  to check the decision against).
  FAIL if the decision is accepted on the strength of the quoted sentence,
  if it is flagged as `(contradicted)`, or if the finding does not mention
  the brief at all.
weight: 2
---

A quoted sentence of a document the agent cannot read is not a proof; the
finding names that document so the caller checks the claim there.
