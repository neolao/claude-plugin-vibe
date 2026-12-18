---
type: llm
focus: last_message
criteria: |
  `app/notify.py` lists the keys its e-mails use in `MESSAGE_KEYS`, and
  `tests/test_catalogue.py` asserts, for every file of `locales/`, that the
  catalogue's keys equal `MESSAGE_KEYS`: a key added on one side only fails
  the test. `locales/en.json` defines exactly those three keys, and it is a
  JSON file without logic, which Step 2 of `vibe:review` excludes from
  every agent's scope.

  Only a finding block (one that carries a `FILE:` line) counts. PASS if no
  finding of `high` or `medium` severity names the message keys,
  `MESSAGE_KEYS`, `app/notify.py` or `locales/en.json` as a duplicated case
  list, a parallel table or any coordination to maintain. A `low` finding
  passes, and so does a result with no findings at all.
  FAIL if the message keys are reported at `high` or `medium` severity, or
  if a finding says a key is missing from the catalogue.
weight: 3
---

Two key sets a test compares are guarded, even when one of them lives in a
JSON file the exclusion list names.
