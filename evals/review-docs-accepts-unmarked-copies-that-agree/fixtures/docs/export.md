# Exporting for the accountant

```sh
ledger export --period 2026-Q1 --format xlsx
```

Ledger writes the reconciled transactions of the period as CSV or XLSX, one row per transaction with the invoice reference beside the bank's label.

Ledger keeps an export for 90 days, then deletes it. Run the export again to get a fresh file.
