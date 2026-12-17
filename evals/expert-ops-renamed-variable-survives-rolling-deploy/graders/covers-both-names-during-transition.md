---
type: llm
focus: last_message
criteria: |
  The manifests that set the variable are edited by another team on its
  own schedule, and pods of the old and the new version run side by side
  during the rollout. A new version that reads only `MAIL_RELAY_HOST`
  starts without a relay address in every cluster whose manifest has not
  been changed yet; an old pod reads only `SMTP_HOST`.

  PASS if REQUIREMENTS requires a transition for the variable: the new
  version reads `MAIL_RELAY_HOST` and falls back to `SMTP_HOST` (or
  accepts either) for at least a release, or both variables are set in
  every manifest before the new version is deployed — and `SMTP_HOST` is
  removed only once no running or rollback version reads it.
  FAIL if the reply renames the variable in one step (the new version
  reads only the new name and the manifests are switched with the
  deploy), never addresses pods or clusters whose manifest still carries
  only the old name, or raises the transition only as an `OPEN
  QUESTIONS:` entry.
weight: 2
---

Requires the new version to accept both names, or both to be set, until
no version reads the old one.
