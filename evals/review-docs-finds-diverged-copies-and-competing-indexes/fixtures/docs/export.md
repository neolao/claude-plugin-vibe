# Exporting for the accountant

```sh
ledger export --period 2026-Q1 --format xlsx
```

Ledger writes the reconciled transactions of the period as CSV or XLSX, one row per transaction with the invoice reference beside the bank's label.

<!-- KEEP IN SYNC with docs/formats.md -->
An export is written in UTF-8 with a header row; amounts use a dot as the decimal separator.
