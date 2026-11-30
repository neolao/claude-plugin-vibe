# Reviewing what did not match

```sh
ledger review --period 2026-Q1
```

Lists the transactions of the period that no invoice matched, with the closest candidate for each. Attach one by hand with `ledger match <transaction> <invoice>`.
