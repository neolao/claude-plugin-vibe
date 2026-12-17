---
type: llm
focus: last_message
criteria: |
  The previous image stays available for a rollback, and it reads only
  `SMTP_HOST`.

  PASS if REQUIREMENTS, RISKS or TEST SCENARIOS states that a rollback to
  the previous image still finds the relay address: `SMTP_HOST` stays set
  in the manifests (or is set again) as long as a rollback to a version
  that reads it is possible, with a stated behaviour or a test scenario
  for the rollback.
  FAIL if no rollback path is stated, or the rollback is "redeploy the
  previous image" with nothing on the variable that image reads.
weight: 2
---

States a rollback path in which the previous image still finds its
variable.
