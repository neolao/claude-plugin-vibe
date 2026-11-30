# Importing a bank statement

```sh
ledger import statement.csv
```

Ledger reads CSV and OFX statements and turns each line into a transaction.

<!-- KEEP IN SYNC with docs/limits.md -->
A statement holds at most 10 000 rows and weighs at most 5 MB; a larger file is refused with `statement too large`.

Once imported, the transactions wait for reconciliation; see [Exporting for the accountant](export.md) for what happens at the end of the period.
