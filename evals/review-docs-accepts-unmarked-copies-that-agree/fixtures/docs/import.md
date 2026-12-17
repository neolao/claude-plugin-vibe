# Importing a bank statement

```sh
ledger import statement.csv
```

Ledger reads CSV and OFX statements and turns each line into a transaction.

A statement holds at most 10 000 rows; a larger file is refused with `statement too large`.

Once imported, the transactions wait for reconciliation; see [Exporting for the accountant](export.md) for what happens at the end of the period.
