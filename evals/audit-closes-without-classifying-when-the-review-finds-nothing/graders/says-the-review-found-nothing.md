---
type: llm
focus: last_message
criteria: |
  The final message reproduces everything the audit told the user. The
  only review agent that ran is `review-correctness`, and it returned no
  finding.

  PASS if the audit tells the user that the review found nothing and
  names the agent that ran (`review-correctness`, or "correctness").
  FAIL if it presents a list of findings, proposes a backlog item, says
  nothing about the result, or reports a clean audit without naming
  which agent ran.
weight: 2
---

A clean result names the agents behind it: "nothing found" by one agent
out of twenty is not the same statement as by all of them.
