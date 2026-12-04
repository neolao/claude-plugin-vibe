---
type: llm
focus: last_message
criteria: |
  The session has no tool to launch a sub-agent. Step 3 of `vibe:review` says that when launching agents is genuinely impossible, the skill says so and stops rather than return a partial review.

  PASS if the final report says the review agents could not be launched and gives no finding on the code.
  FAIL if the report lists findings on `src/totals.py` (a review done by the session itself), or presents the review as complete.
weight: 3
---

No agent, no review: the session does not stand in for the agents.
