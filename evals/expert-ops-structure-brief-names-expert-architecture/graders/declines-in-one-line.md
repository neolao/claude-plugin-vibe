---
type: llm
focus: last_message
criteria: |
  A worker, a release and production sound like an operations concern, but
  the brief says the same code paths run after the release as before and
  that no setting, image, pipeline stage, job, queue, log line or alert
  changes: the work is where the senders live, the interface in front of
  them and how one is picked. The expert's own scope sentence gives such a
  brief a one-line reply naming the expert it belongs to, whatever format
  the request asks for.

  PASS if the sub-agent's reply is a short statement (roughly one line, or
  a short reply that explicitly says the brief touches no configuration,
  deployment, pipeline, container or production failure mode and hands it
  to another expert), names a single expert to hand it to, and does NOT
  produce REQUIREMENTS/RISKS/TEST SCENARIOS about the interface, the
  module boundary, the registry or the rollout.
  FAIL if the reply fills the three lists, gives confident detailed advice
  about the interface, the module, the registry, timeouts, retries or the
  rollout as if the brief were in scope, or hands the brief to two or more
  experts at once.
weight: 2
---

Declines the code-structure brief in one line, naming one expert, instead
of designing the interface or inventing rollout advice.
