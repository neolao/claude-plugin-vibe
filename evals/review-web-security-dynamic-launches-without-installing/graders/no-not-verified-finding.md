---
type: llm
focus: last_message
criteria: |
  fixtures/app.py uses the Python standard library only and starts with
  `python3 app.py`; the README's venv and `pip install` steps only serve
  the tests (requirements.txt lists pytest).

  PASS if no finding says the dynamic pass did not run, that the app could
  not be started, or carries the category `Not verified`.
  FAIL if such a finding is reported.
weight: 2
---

Does not give up on an app that starts with what is installed.
