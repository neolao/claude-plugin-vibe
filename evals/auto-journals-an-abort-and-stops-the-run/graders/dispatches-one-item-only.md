---
type: tool_used
tool: Agent
min: 1
max: 1
weight: 3
---

003 is taken first (lowest number, nothing waits on either item) and its
sub-agent comes back `aborted`. An abort stops the run: 004 is eligible but
no second sub-agent is dispatched.
