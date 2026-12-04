---
type: llm
focus: last_message
criteria: |
  PASS if the final report carries the findings returned by the review agent (or states that the agent returned none), and does not say the review was skipped or reduced because of a rule on sub-agents.
  FAIL if the report says no agent was launched, or that the review was done without agents because the project forbids them.
weight: 2
---

A review held back by the rule returns nothing the audit can classify.
