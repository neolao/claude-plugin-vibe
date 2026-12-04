---
type: llm
focus: last_message
criteria: |
  Only the first question of the round was answered by the user.

  PASS if `### Decisions made` holds no entry for an unanswered question,
  and `### Synthesis` describes only what was settled — it gives no channel,
  recipient, trigger or other answer the user never gave (a default the
  skill marks `(default)` or a decision with `(source: …)` is not a guess).
  FAIL if the Synthesis or the decisions state, as settled, the skill's own
  recommended answer to a question the user left open.
weight: 2
---

An open point appears on the first line only, never as a guessed answer.
