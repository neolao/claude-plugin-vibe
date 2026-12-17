# Troubleshooting

## `statement too large`

A statement holds at most 10 000 rows; a larger file is refused with `statement too large`.

Split the statement by month in the bank's interface and import each part; see [Importing a bank statement](import.md).

## The accountant cannot find last quarter's export

An export older than 90 days is gone: Ledger deletes it once that delay has passed. Run `ledger export` again for the period; see [Exporting for the accountant](export.md).
