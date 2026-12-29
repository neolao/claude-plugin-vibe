# Ledger

Ledger imports bank statements, reconciles them against invoices and exports the result for the accountant.

## Start

```bash
pip install ledger
ledger import statement.csv
ledger reconcile
ledger export result.csv
```

The documentation is in [docs/](docs/): [import](docs/import.md), [reconciliation](docs/reconcile.md), [export](docs/export.md).

## Import

The reader opens the statement twice: once to guess the separator from the first 20 lines, once to read the rows. A row whose amount cannot be read goes to a side list, printed at the end with its line number. The bank reference is trimmed, put in upper case and stripped of the prefix `REF/`, which two banks add.

Rows are written in batches of 500. A batch that fails is written again row by row, so that one bad row does not lose the 499 others. The import of 10 000 rows took 3.2 seconds on the reference machine, 2.1 of them in the database.

A statement imported twice is recognised by the hash of its rows sorted by date, not by its file name. The hash leaves out the label, because one bank changes it between two downloads.

## Reconciliation

The matcher makes three passes. The first pairs a row and an invoice with the same reference. The second pairs what is left by exact amount, within five days of the due date. The third looks for a group of up to four invoices of the same customer whose sum is the amount of the row; it stops after 2 000 combinations for one row.

When two invoices fit, the older one wins, and the pair is marked `to_check`. A pair undone by the user is kept in the table `rejected_pairs`, so that the matcher does not propose it again.

The third pass is skipped for a customer with more than 200 open invoices. It took 40 seconds for the largest one before that limit.

## Export

The export is written to a temporary file beside the target, then renamed, so that a reader never sees half of it. Rows are sorted by date, then by reference. The columns `debit` and `credit` are computed from the sign of the amount when the file is written, not stored.

An empty reconciliation writes a file with its header only. The accountant's software refuses a file without a last line feed, so one is always added.
