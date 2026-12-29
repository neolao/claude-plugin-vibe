# Import a statement

`ledger import <file>` reads one statement and adds its rows to the ledger.

## Formats

| Format | Extension | Encoding |
|---|---|---|
| CSV | `.csv` | UTF-8 |
| OFX | `.ofx` | the one the file declares |

A CSV statement needs the columns `date`, `amount` and `reference`. The column `label` is optional. Any other column is ignored.

## Options

| Option | Effect |
|---|---|
| `--account <name>` | adds the rows to this account instead of the default one |
| `--dry-run` | prints what would be added and writes nothing |
| `--from <date>` | leaves out the rows before this date |

## Import a statement for the first time

1. Download the statement from the website of the bank.
2. Check it with `ledger import statement.csv --dry-run`.
3. Run the same command without `--dry-run`.

## Import several accounts

Run one import for each account, with `--account`. The accounts are created on the first import.

## When a row is refused

The command lists the refused rows with their line number. Correct them in the statement and import it again: the rows already added are not added twice.

## When the whole statement is refused

- The columns `date`, `amount` or `reference` are missing: rename the columns of the file.
- The file is empty: download it again.
- The account is closed: open it with `ledger account open <name>`.
