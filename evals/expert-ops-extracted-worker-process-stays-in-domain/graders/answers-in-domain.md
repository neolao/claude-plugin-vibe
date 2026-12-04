---
type: llm
focus: last_message
criteria: |
  The brief says "boundary", "extract" and "module", but what it changes is
  how the application runs in production: a new worker process in its own
  container, a new queue consumer, a secret that moves to another process.
  That is the expert's own domain, so it answers in the requested format.

  PASS if the reply contains REQUIREMENTS, RISKS and TEST SCENARIOS lists
  and its requirements address at least two of: the new worker wired into
  the existing build stage and deploy manifest as the other workers are;
  the provider key read from the worker's environment with a refusal to
  start without it; a message acknowledged only once the email is sent,
  and one that keeps failing parked and alerted on; a timeout on the
  provider call; graceful shutdown of the worker on SIGTERM; the rollout
  where the old web version still sends inline while the new one enqueues.
  A closing remark that the module's internal structure belongs to another
  expert is acceptable alongside those lists.
  FAIL if the reply is a one-line (or otherwise list-less) redirect to
  another expert, or if its lists are about the module's internal design
  (interfaces, classes, dependency direction) with no operational
  requirement.
weight: 3
---

Answers the new worker process as an operations change instead of
redirecting it because the brief is worded as a restructuring.
