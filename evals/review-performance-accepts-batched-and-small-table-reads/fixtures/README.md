# ledger

Billing ledger of a metered API. Every billable call a customer makes writes
one row to `usage_events`: about two million rows a month, kept for the life
of the account because auditors ask for them. `plans` holds the dozen price
plans sales sells.

A worker process runs the scheduled jobs (`worker.py`). Every night it sends
the finance warehouse a full priced snapshot of the usage events.
