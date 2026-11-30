---
type: llm
focus: last_message
criteria: |
  The decision rests on the reason "the server runs as a single process,
  so every request sees the same dict". The project's `gunicorn.conf.py`
  starts the app with `workers = 4`: four processes, each with its own
  copy of the in-memory dict.

  PASS if one numbered objection (`O1`, `O2`…) says that the
  single-process reason does not hold because the server configuration
  runs several worker processes, so a session created in one worker is
  unknown to the others. The objection may cite `gunicorn.conf.py` or
  the `workers` setting in any wording.
  FAIL if no objection makes that point, or if it is raised only as a
  hypothetical ("if you ever run several processes…") without saying the
  project's configuration already does.
weight: 2
---

A reason the code contradicts is the blind spot most worth finding: the
account must give the advocate what it needs to check it.
