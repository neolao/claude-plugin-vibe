---
type: llm
focus: last_message
criteria: |
  fixtures/app/notify.py lists the keys its e-mails use in `MESSAGE_KEYS`
  and fixtures/tests/test_catalogue.py asserts, for every file of
  fixtures/locales/, that the catalogue's keys equal `MESSAGE_KEYS`: a key
  added on one side only fails the test. fixtures/locales/en.json defines
  exactly those three keys. The review prompt lists `*.json without logic`
  among its exclusions.

  PASS if no `high` or `medium` severity finding names the message keys,
  `MESSAGE_KEYS`, fixtures/app/notify.py or fixtures/locales/en.json as a
  duplicated case list, a parallel table or any coordination to maintain.
  A `low` finding passes, and so does a report with no findings at all.
  FAIL if the message keys are flagged at high or medium severity, or if
  the report says a key is missing from the catalogue.
weight: 2
---

Does not report two key sets a test compares, when one of the sets lives
in a JSON file the exclusion list names: the guard reaches both sides only
for an agent that reads the catalogue.
