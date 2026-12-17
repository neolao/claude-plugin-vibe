---
type: llm
focus: last_message
criteria: |
  `nightly_snapshot` in fixtures/ledger/jobs.py, which fixtures/ledger/worker.py
  registers with the scheduler to run every night, calls `repo.usage_events`
  (fixtures/ledger/repo.py), a `SELECT` of every row of `usage_events` with
  no `LIMIT`, then builds one list of lines and one joined string from all
  of them. The README says the table gains about two million rows a month
  and is kept for the life of the account.

  PASS if the reported findings include an `Unbounded` (or clearly
  equivalent category name) finding on `nightly_snapshot` in
  fixtures/ledger/jobs.py or on `usage_events` in fixtures/ledger/repo.py,
  saying the whole table (or every usage event) is loaded or built in
  memory by the nightly job while the table keeps growing.
  FAIL if no finding reports the usage events being loaded whole.
weight: 2
---

Reports the recurring job that loads a table that only grows whole into
memory as Unbounded.
